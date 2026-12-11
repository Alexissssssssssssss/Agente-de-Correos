# 🤖 Agente Inteligente de Gestión de Correos

Agente IA que conecta **Telegram + Gemini + Gmail** para gestionar correos electrónicos mediante comandos de texto.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.31.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Características

- ✅ Bot de Telegram interactivo
- 🧠 IA con Google Gemini (GRATIS)
- 📧 Integración con Gmail
- 📊 Visualización del flujo tipo n8n
- 🎮 Interfaz con Streamlit
- 🔐 Códigos de verificación

## 🚀 Demo Rápido

```bash
# 1. Clonar repositorio
git clone https://github.com/Alexissssssssssssss/Agente-de-Correos.git
cd Agente-de-Correos

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar credenciales (ver abajo)
# Edita el archivo .env

# 4. Ejecutar bot de Telegram
python bot_telegram.py

# 5. Ejecutar interfaz visual
streamlit run app.py
```

## 📋 Requisitos Previos

- Python 3.8 o superior
- Cuenta de Gmail
- Cuenta de Telegram
- API Key de Google Gemini (gratis)

## 🔑 Configuración

### 1. Bot de Telegram

1. Abre Telegram y busca `@BotFather`
2. Envía `/newbot` y sigue las instrucciones
3. Guarda el token que te da

### 2. Google Gemini (IA Gratis)

1. Ve a: https://aistudio.google.com/app/apikey
2. Crea una API Key
3. Cópiala

### 3. Gmail

1. Ve a: https://myaccount.google.com/apppasswords
2. Genera una contraseña de aplicación
3. Cópiala (sin espacios)

### 4. Archivo .env

Crea un archivo `.env` en la raíz del proyecto:

```env
TELEGRAM_BOT_TOKEN=tu_token_aqui
TELEGRAM_CHAT_ID=tu_chat_id_aqui
GMAIL_EMAIL=tu_email@gmail.com
GMAIL_PASSWORD=tu_contraseña_de_aplicacion
GEMINI_API_KEY=tu_api_key_aqui
```

## 📱 Uso

### Bot de Telegram

```
# Iniciar bot
python bot_telegram.py

# Envía mensajes a tu bot:
"Resume mis correos importantes"
"Muéstrame correos de hoy"
"Busca correos sin leer"
```

### Interfaz Visual

```bash
streamlit run app.py
# Se abre en http://localhost:8501
```

## 🏗️ Estructura del Proyecto

```
Agente-de-Correos/
├── app.py                      # Interfaz Streamlit
├── bot_telegram.py             # Bot de Telegram
├── agente_real.py              # Lógica del agente
├── .env                        # Credenciales (NO SUBIR)
├── requirements.txt            # Dependencias
├── README.md                   # Este archivo
└── docs/                       # Documentación adicional
```

## 🎓 Proyecto Académico

Este proyecto es parte de la **Actividad Integradora de Agentes IA**.

- **Matriz MIT**: Cuadrante Rutinario
- **Arquitectura**: Telegram → IA → Gmail → Telegram
- **Guardrails**: Validación, seguridad, auditoría

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea tu rama (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Añadir nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## 📄 Licencia

MIT License - Uso educativo

## 👨‍💻 Autor

**Jhoan Machado**
- GitHub: [@Alexissssssssssssss](https://github.com/Alexissssssssssssss)
- Email: jhon.machado@est.iudigital.edu.co

## ⚠️ Seguridad

- NUNCA subas tu archivo `.env` a GitHub
- Usa contraseñas de aplicación, no contraseñas reales
- Revisa los permisos de las APIs

---

**Desarrollado con ❤️ para IU Digital - 2026**

- ✅ Recibe comandos por Telegram
- 🧠 Procesa con IA (Google Gemini - GRATIS)
- 📧 Consulta y gestiona Gmail
- 📊 Visualización del flujo tipo n8n
- 🎮 Interfaz interactiva con Streamlit
- 🔐 Genera códigos de verificación

## 🎯 Flujo de Operación

```
Usuario → Telegram Bot → IA (Gemini) → Gmail → Telegram Bot → Usuario
                           ↓
                    Código de Verificación
```

## 📦 Instalación

### 1. Instalar Python (si no lo tienes)
Descarga desde: https://www.python.org/downloads/

### 2. Clonar o descargar este proyecto

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🔑 Configuración de Credenciales

### 📱 1. Token de Telegram Bot

1. Abre Telegram
2. Busca `@BotFather`
3. Escribe `/newbot`
4. Sigue las instrucciones
5. Guarda el TOKEN que te da
6. Para obtener tu CHAT_ID:
   - Envía un mensaje a tu bot
   - Visita: `https://api.telegram.org/bot<TU_TOKEN>/getUpdates`
   - Busca `"chat":{"id": NUMERO}`

### 🧠 2. API Key de Google Gemini (GRATIS)

1. Ve a: https://aistudio.google.com/app/apikey
2. Haz clic en "Get API Key" o "Crear clave de API"
3. Copia la clave

### 📧 3. Credenciales de Gmail

**Opción Recomendada: Contraseña de Aplicación**

1. Ve a: https://myaccount.google.com/security
2. Activa "Verificación en 2 pasos" (si no la tienes)
3. Busca "Contraseñas de aplicaciones"
4. Selecciona "Correo" y tu dispositivo
5. Copia la contraseña de 16 caracteres

### 4. Configurar archivo `.env`

Edita el archivo `.env` y agrega tus credenciales:

```env
TELEGRAM_BOT_TOKEN=tu_token_de_botfather
TELEGRAM_CHAT_ID=tu_chat_id_numero
GMAIL_EMAIL=tu_email@gmail.com
GMAIL_PASSWORD=tu_contraseña_de_aplicacion
GEMINI_API_KEY=tu_api_key_de_gemini
```

## 🚀 Uso

### Modo Demo (Sin credenciales - Simulación)

```bash
streamlit run app.py
```

La aplicación se abrirá en: http://localhost:8501

Selecciona "🧪 Demo (Simulación)" en el sidebar.

### Modo Producción (Con credenciales - Real)

1. Configura todas las credenciales en `.env`
2. Ejecuta:

```bash
streamlit run app.py
```

3. Selecciona "🚀 Producción (Real)" en el sidebar
4. Haz clic en "▶️ Iniciar Agente"

## 🎮 Uso del Bot de Telegram

Una vez configurado, puedes enviar mensajes como:

- "Resume mis correos importantes de hoy"
- "Busca correos de Juan"
- "Muéstrame correos sin leer"
- "Lista correos recientes"

El bot responderá con:
- Resumen de correos
- Código de verificación
- Estado de la operación

## 📂 Estructura del Proyecto

```
BOT/
├── app.py                              # Aplicidad principal Streamlit
├── agente_real.py                      # Implementación real del agente
├── requirements.txt                    # Dependencias
├── .env                               # Credenciales (NO COMPARTIR)
├── .env.example                       # Ejemplo de credenciales
├── README.md                          # Este archivo
├── INSTRUCCIONES_CREDENCIALES.md      # Guía detallada
└── Actividad_Integradora_*.pdf        # Documentos del proyecto
```

## 🎓 Actividad Integradora

Este proyecto cumple con los requerimientos de la **Actividad Integradora de Agentes IA**.

### Componentes según Matriz MIT:

- **Cuadrante**: Rutinario (Baja Ambigüedad / Bajo Riesgo)
- **Frame**: IA (interpreta solicitudes)
- **Act**: IA (ejecuta consultas)
- **Learn**: Humano (supervisa resultados)

### Guardrails de Seguridad:

- ✅ No envía correos sin autorización
- ✅ No elimina información
- ✅ No comparte credenciales
- ✅ Valida usuarios autorizados
- ✅ Genera códigos de verificación

## 🛠️ Troubleshooting

### Error: "No module named 'streamlit'"
```bash
pip install streamlit
```

### Error: "Invalid Telegram token"
Verifica que copiaste el token completo de @BotFather

### Error: "Gmail authentication failed"
Usa una contraseña de aplicación, no tu contraseña normal

### Error: "Gemini API key invalid"
Verifica que la API key sea correcta y que el servicio esté activo

## 📊 Demo en Video

[Aquí puedes agregar un enlace a un video demo]

## 🤝 Contribuciones

Este es un proyecto educativo. Siéntete libre de mejorarlo.

## 📄 Licencia

MIT License - Uso educativo

## ⚠️ Seguridad

- **NUNCA** compartas tu archivo `.env`
- **NUNCA** subas credenciales a GitHub
- Usa contraseñas de aplicación, no contraseñas reales
- Revisa los permisos de las APIs

## 📧 Soporte

Para dudas sobre la actividad, consulta con tu instructor.

---

**Desarrollado con ❤️ para la Actividad Integradora de Agentes IA**
