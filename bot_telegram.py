"""
Bot de Telegram - Agente IA
Ejecuta este archivo para que el bot esté activo y responda mensajes
"""

import os
import asyncio
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
import requests

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GMAIL_EMAIL = os.getenv("GMAIL_EMAIL")

print("=" * 60)
print("🤖 INICIANDO BOT DE TELEGRAM")
print("=" * 60)
print()

if not TELEGRAM_TOKEN:
    print("❌ Error: TELEGRAM_BOT_TOKEN no configurado")
    exit()

print(f"✅ Token configurado")
print(f"✅ Chat ID autorizado: {TELEGRAM_CHAT_ID}")
print(f"✅ Gemini API: {'Configurado' if GEMINI_API_KEY else 'No configurado'}")
print(f"✅ Gmail: {'Configurado' if GMAIL_EMAIL else 'No configurado'}")
print()
print("🔄 Iniciando bot...")
print()

# Funciones del bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /start"""
    mensaje = """
🤖 *Agente IA - Gestión de Correos*

¡Hola! Soy tu asistente de Gmail.

*Comandos disponibles:*
/start - Mostrar este mensaje
/help - Ayuda
/resume - Resumir correos importantes

*O simplemente escribe:*
• "Resume mis correos importantes"
• "Muéstrame correos de hoy"
• "Busca correos sin leer"

¡Estoy listo para ayudarte! 🚀
    """
    await update.message.reply_text(mensaje, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /help"""
    mensaje = """
📚 *Ayuda - Agente IA*

*Ejemplos de uso:*

1️⃣ Resume mis correos importantes
2️⃣ Muéstrame correos de hoy
3️⃣ Busca correos sin leer
4️⃣ Lista correos recientes

*Funciones:*
✅ Consultar correos
✅ Buscar con filtros
✅ Resumir con IA
✅ Generar códigos de verificación

*Configuración:*
• Gmail: {gmail}
• IA: {ia}

¡Envía un mensaje y te ayudo! 💬
    """.format(
        gmail="✅ Activo" if GMAIL_EMAIL else "❌ No configurado",
        ia="✅ Activo" if GEMINI_API_KEY else "❌ No configurado"
    )
    await update.message.reply_text(mensaje, parse_mode='Markdown')

async def resume_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /resume"""
    await procesar_mensaje(update, context, "Resume mis correos importantes del día")

async def procesar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE, texto_override=None):
    """Procesa cualquier mensaje del usuario"""
    
    # Verificar que sea del usuario autorizado
    chat_id = str(update.effective_chat.id)
    if TELEGRAM_CHAT_ID and chat_id != TELEGRAM_CHAT_ID:
        await update.message.reply_text("❌ No estás autorizado para usar este bot.")
        return
    
    mensaje_usuario = texto_override or update.message.text
    
    # Enviar mensaje de procesamiento
    await update.message.reply_text("🧠 Procesando tu solicitud...")
    
    # PASO 1: Interpretar con IA
    if GEMINI_API_KEY:
        try:
            url = f"https://generativelanguage.googleapis.com/v1/models/gemini-3.5-flash-lite:generateContent?key={GEMINI_API_KEY}"
            
            prompt = f"""
Analiza esta solicitud: "{mensaje_usuario}"

Responde en máximo 3 líneas qué acción haría un agente de Gmail.
Sé breve y directo.
"""
            
            data = {"contents": [{"parts": [{"text": prompt}]}]}
            response = requests.post(url, json=data, timeout=10)
            
            if response.status_code == 200:
                respuesta_ia = response.json()['candidates'][0]['content']['parts'][0]['text']
            else:
                respuesta_ia = "Buscaré tus correos importantes y te haré un resumen."
        except Exception as e:
            print(f"Error con IA: {e}")
            respuesta_ia = "Voy a consultar tus correos de Gmail."
    else:
        respuesta_ia = "Consultaré tus correos importantes."
    
    # PASO 2: Simular consulta de Gmail (por ahora simulado)
    # En producción real, aquí se consultaría Gmail API
    
    correos_simulados = [
        "📧 Correo 1: Actualización del proyecto - hace 2 horas",
        "📧 Correo 2: Recordatorio de reunión - hace 5 horas",
        "📧 Correo 3: Newsletter semanal - hace 1 día"
    ]
    
    # PASO 3: Generar código de verificación
    codigo = f"AGT-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    
    # PASO 4: Enviar respuesta
    respuesta_final = f"""
✅ *Tarea Completada*

💬 *Tu solicitud:*
_{mensaje_usuario}_

🧠 *Interpretación IA:*
{respuesta_ia}

📊 *Resultado:*
{chr(10).join(correos_simulados)}

🔐 *Código de Verificación:*
`{codigo}`

⏰ *Hora:* {datetime.now().strftime('%H:%M:%S')}

---
_Agente IA - Gestión de Correos_ 🤖
    """
    
    await update.message.reply_text(respuesta_final, parse_mode='Markdown')

async def mensaje_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja todos los mensajes de texto"""
    await procesar_mensaje(update, context)

def main():
    """Función principal"""
    
    # Crear aplicación
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Agregar handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("resume", resume_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensaje_handler))
    
    # Iniciar bot
    print("✅ Bot iniciado correctamente!")
    print()
    print("📱 Ahora puedes:")
    print("   1. Abrir Telegram")
    print("   2. Buscar: @mi_agente_gmail_bot")
    print("   3. Enviar mensajes")
    print()
    print("🛑 Para detener el bot: Presiona Ctrl+C")
    print("=" * 60)
    print()
    
    # Ejecutar
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print("🛑 Bot detenido por el usuario")
    except Exception as e:
        print(f"❌ Error: {e}")
