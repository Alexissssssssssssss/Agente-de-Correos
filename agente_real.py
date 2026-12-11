"""
Implementación real del Agente de Telegram + IA + Gmail
Este módulo contiene las funciones reales para interactuar con las APIs
"""

import os
import asyncio
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import google.generativeai as genai
from telegram import Bot, Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pickle
from dotenv import load_dotenv

load_dotenv()

# Configuración de Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# Configuración de Telegram
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Configuración de Gmail
GMAIL_EMAIL = os.getenv("GMAIL_EMAIL")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD")

# Scopes para Gmail API
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly',
          'https://www.googleapis.com/auth/gmail.send']


class AgenteGmail:
    """Clase para manejar operaciones con Gmail"""
    
    def __init__(self):
        self.service = None
        
    def autenticar(self):
        """Autentica con Gmail API"""
        creds = None
        
        # Token guardado previamente
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)
        
        # Si no hay credenciales válidas, solicitar login
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                # Usar contraseña de aplicación simple (menos seguro pero más fácil)
                return False
        
        self.service = build('gmail', 'v1', credentials=creds)
        return True
    
    def buscar_correos(self, query: str = "is:important after:2024/01/01", max_results: int = 10) -> List[Dict]:
        """Busca correos según una query"""
        try:
            if not self.service:
                return []
            
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            correos = []
            
            for message in messages:
                msg = self.service.users().messages().get(
                    userId='me',
                    id=message['id'],
                    format='full'
                ).execute()
                
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'Sin asunto')
                from_email = next((h['value'] for h in headers if h['name'] == 'From'), 'Desconocido')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Fecha desconocida')
                
                correos.append({
                    'id': message['id'],
                    'subject': subject,
                    'from': from_email,
                    'date': date,
                    'snippet': msg.get('snippet', '')
                })
            
            return correos
        except Exception as e:
            print(f"Error buscando correos: {e}")
            return []
    
    def enviar_correo(self, destinatario: str, asunto: str, cuerpo: str) -> bool:
        """Envía un correo electrónico"""
        try:
            if not self.service:
                return False
            
            message = MIMEMultipart()
            message['to'] = destinatario
            message['subject'] = asunto
            message.attach(MIMEText(cuerpo, 'html'))
            
            raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
            
            self.service.users().messages().send(
                userId='me',
                body={'raw': raw}
            ).execute()
            
            return True
        except Exception as e:
            print(f"Error enviando correo: {e}")
            return False


class AgenteIA:
    """Clase para manejar la IA con Gemini"""
    
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        self.model_name = "gemini-3.5-flash-lite"
    
    def interpretar_solicitud(self, mensaje: str) -> Dict:
        """Interpreta la solicitud del usuario usando IA"""
        if not self.api_key:
            return {
                'accion': 'consultar',
                'query': 'is:important',
                'confianza': 0.5
            }
        
        try:
            import requests
            
            prompt = f"""
Eres un asistente que interpreta solicitudes sobre correos electrónicos.
El usuario dice: "{mensaje}"

Analiza la solicitud e identifica:
1. La acción principal (consultar, buscar, leer, resumir, redactar, enviar)
2. Los filtros de búsqueda en Gmail (ej: "is:important", "from:persona@email.com", "after:2024/01/01")
3. El nivel de confianza (0.0 a 1.0)

Responde SOLO en formato JSON así:
{{
    "accion": "consultar|buscar|leer|resumir|redactar|enviar",
    "query": "query de Gmail",
    "confianza": 0.8
}}
"""
            
            url = f"https://generativelanguage.googleapis.com/v1/models/{self.model_name}:generateContent?key={self.api_key}"
            data = {"contents": [{"parts": [{"text": prompt}]}]}
            
            response = requests.post(url, json=data)
            if response.status_code == 200:
                texto = response.json()['candidates'][0]['content']['parts'][0]['text']
                import json
                resultado = json.loads(texto.strip())
                return resultado
            else:
                return {'accion': 'consultar', 'query': 'is:important', 'confianza': 0.5}
            
        except Exception as e:
            print(f"Error en IA: {e}")
            return {
                'accion': 'consultar',
                'query': 'is:important',
                'confianza': 0.5
            }
    
    def resumir_correos(self, correos: List[Dict]) -> str:
        """Resume una lista de correos usando IA"""
        if not self.api_key or not correos:
            return "No hay correos para resumir."
        
        try:
            import requests
            
            correos_texto = "\n\n".join([
                f"- De: {c['from']}\n  Asunto: {c['subject']}\n  Fecha: {c['date']}\n  Resumen: {c['snippet']}"
                for c in correos
            ])
            
            prompt = f"""
Resume los siguientes correos de forma clara y concisa:

{correos_texto}

Genera un resumen estructurado con los puntos más importantes.
"""
            
            url = f"https://generativelanguage.googleapis.com/v1/models/{self.model_name}:generateContent?key={self.api_key}"
            data = {"contents": [{"parts": [{"text": prompt}]}]}
            
            response = requests.post(url, json=data)
            if response.status_code == 200:
                texto = response.json()['candidates'][0]['content']['parts'][0]['text']
                return texto
            else:
                return f"Encontrados {len(correos)} correos importantes."
            
        except Exception as e:
            print(f"Error resumiendo: {e}")
            return f"Encontrados {len(correos)} correos importantes."


class AgenteTelegram:
    """Clase para manejar el bot de Telegram"""
    
    def __init__(self, token: str):
        self.token = token
        self.bot = Bot(token=token)
        self.agente_gmail = AgenteGmail()
        self.agente_ia = AgenteIA()
    
    async def enviar_mensaje(self, chat_id: str, texto: str):
        """Envía un mensaje por Telegram"""
        try:
            await self.bot.send_message(chat_id=chat_id, text=texto, parse_mode='Markdown')
            return True
        except Exception as e:
            print(f"Error enviando mensaje Telegram: {e}")
            return False
    
    async def procesar_mensaje(self, mensaje: str, chat_id: str) -> Dict:
        """Procesa un mensaje del usuario - FLUJO COMPLETO"""
        
        resultado = {
            'exito': False,
            'pasos': [],
            'codigo': None
        }
        
        try:
            # PASO 1: Recibir mensaje de Telegram
            resultado['pasos'].append({
                'paso': 1,
                'nombre': 'Telegram Bot - Recepción',
                'estado': 'completado',
                'mensaje': f'Mensaje recibido: "{mensaje}"'
            })
            
            # PASO 2: Procesar con IA
            await self.enviar_mensaje(chat_id, "🧠 Procesando tu solicitud con IA...")
            
            interpretacion = self.agente_ia.interpretar_solicitud(mensaje)
            
            resultado['pasos'].append({
                'paso': 2,
                'nombre': 'IA Web Search (Gemini)',
                'estado': 'completado',
                'mensaje': f"Acción: {interpretacion['accion']}, Query: {interpretacion['query']}"
            })
            
            # PASO 3: Consultar Gmail
            await self.enviar_mensaje(chat_id, "📧 Consultando Gmail...")
            
            correos = self.agente_gmail.buscar_correos(query=interpretacion['query'])
            
            if correos:
                resumen = self.agente_ia.resumir_correos(correos)
                resultado['pasos'].append({
                    'paso': 3,
                    'nombre': 'Gmail',
                    'estado': 'completado',
                    'mensaje': f"Encontrados {len(correos)} correos"
                })
            else:
                resumen = "No se encontraron correos con esos criterios."
                resultado['pasos'].append({
                    'paso': 3,
                    'nombre': 'Gmail',
                    'estado': 'completado',
                    'mensaje': "No se encontraron correos"
                })
            
            # PASO 4: Enviar respuesta por Telegram
            codigo_verificacion = f"AGT-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
            resultado['codigo'] = codigo_verificacion
            
            mensaje_final = f"""
✅ *Tarea Completada*

📊 *Resumen:*
{resumen}

🔐 *Código de Verificación:*
`{codigo_verificacion}`

⏰ *Hora:* {datetime.now().strftime('%H:%M:%S')}
"""
            
            await self.enviar_mensaje(chat_id, mensaje_final)
            
            resultado['pasos'].append({
                'paso': 4,
                'nombre': 'Telegram Bot - Respuesta',
                'estado': 'completado',
                'mensaje': 'Respuesta enviada al usuario'
            })
            
            resultado['exito'] = True
            
        except Exception as e:
            resultado['error'] = str(e)
            await self.enviar_mensaje(chat_id, f"❌ Error: {str(e)}")
        
        return resultado


# Funciones de utilidad
async def test_agente():
    """Función para probar el agente completo"""
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("❌ Faltan credenciales de Telegram")
        return
    
    agente = AgenteTelegram(TELEGRAM_TOKEN)
    mensaje_test = "Resume mis correos importantes de hoy"
    
    print("🚀 Iniciando prueba del agente...")
    resultado = await agente.procesar_mensaje(mensaje_test, TELEGRAM_CHAT_ID)
    
    print("\n📊 Resultado:")
    for paso in resultado['pasos']:
        print(f"  ✓ Paso {paso['paso']}: {paso['nombre']} - {paso['estado']}")
        print(f"    {paso['mensaje']}")
    
    if resultado['exito']:
        print(f"\n✅ Código: {resultado['codigo']}")
    else:
        print(f"\n❌ Error: {resultado.get('error', 'Desconocido')}")


if __name__ == "__main__":
    # Ejecutar prueba
    asyncio.run(test_agente())
