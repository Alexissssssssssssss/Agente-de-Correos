import streamlit as st
import os
import time
import json
from datetime import datetime
import plotly.graph_objects as go
from dotenv import load_dotenv
import asyncio
from pathlib import Path

# Cargar variables de entorno
load_dotenv()

# Leer credenciales de Streamlit Secrets (Cloud) o .env (Local)
def get_config(key, default=""):
    """Lee configuración de Streamlit secrets o variables de entorno"""
    try:
        # Intentar leer de Streamlit secrets (cuando está en Cloud)
        if hasattr(st, 'secrets') and key in st.secrets:
            return st.secrets[key]
    except:
        pass
    # Si no, leer de variables de entorno (.env local)
    return os.getenv(key, default)

# Configuración de la página
st.set_page_config(
    page_title="Agente IA - Telegram + Gmail",
    page_icon="🤖",
    layout="wide"
)

# CSS personalizado para mejorar el diseño
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        color: #000000 !important;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        color: #155724 !important;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 5px solid #17a2b8;
        color: #0c5460 !important;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        color: #856404 !important;
    }
    .error-box {
        background-color: #f8d7da;
        border-left: 5px solid #dc3545;
        color: #721c24 !important;
    }
    .step-container {
        padding: 15px;
        margin: 10px 0;
        border-radius: 8px;
        background-color: #f8f9fa;
        border: 2px solid #dee2e6;
    }
    /* Sidebar fixes para modo oscuro */
    [data-testid="stSidebar"] {
        background-color: #1E1E1E;
    }
    [data-testid="stSidebar"] .stMarkdown {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] h2 {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] p {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] label {
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] .element-container {
        color: #FFFFFF !important;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<div class="main-header">🤖 Agente Inteligente de Gestión de Correos</div>', unsafe_allow_html=True)
st.markdown("### Telegram + IA (Gemini) + Gmail")

# Función para crear el diagrama de flujo interactivo
def crear_diagrama_flujo(estado_actual=0, estados_completados=[]):
    """
    Crea un diagrama de flujo visual usando Plotly
    estado_actual: paso actual en ejecución (0-3)
    estados_completados: lista de pasos completados
    """
    
    # Definir los nodos
    nodos = [
        {"nombre": "Telegram Bot", "icono": "📱", "posicion": (0, 0), "color": "#0088cc"},
        {"nombre": "IA Web Search", "icono": "🧠", "posicion": (1, 0), "color": "#7c4dff"},
        {"nombre": "Gmail", "icono": "📧", "posicion": (2, 0), "color": "#ea4335"},
        {"nombre": "Telegram Bot", "icono": "📱", "posicion": (3, 0), "color": "#0088cc"}
    ]
    
    # Crear figura
    fig = go.Figure()
    
    # Agregar conexiones (líneas)
    for i in range(len(nodos) - 1):
        x0, y0 = nodos[i]["posicion"]
        x1, y1 = nodos[i+1]["posicion"]
        
        # Color de la línea según el estado
        if i in estados_completados:
            color = "#28a745"  # Verde para completado
            width = 4
        elif i == estado_actual:
            color = "#ffc107"  # Amarillo para en proceso
            width = 4
        else:
            color = "#cccccc"  # Gris para pendiente
            width = 2
            
        fig.add_trace(go.Scatter(
            x=[x0, x1],
            y=[y0, y1],
            mode='lines',
            line=dict(color=color, width=width),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Agregar nodos
    for i, nodo in enumerate(nodos):
        x, y = nodo["posicion"]
        
        # Determinar el color del nodo
        if i in estados_completados:
            marker_color = "#28a745"  # Verde
            size = 80
        elif i == estado_actual:
            marker_color = "#ffc107"  # Amarillo
            size = 90
        else:
            marker_color = nodo["color"]
            size = 70
        
        # Agregar el nodo
        fig.add_trace(go.Scatter(
            x=[x],
            y=[y],
            mode='markers+text',
            marker=dict(size=size, color=marker_color, line=dict(width=3, color='white')),
            text=f"{nodo['icono']}<br>{nodo['nombre']}",
            textposition="bottom center",
            textfont=dict(size=14, color='#333'),
            showlegend=False,
            hovertemplate=f"<b>{nodo['nombre']}</b><br>Paso {i+1}<extra></extra>"
        ))
        
        # Agregar número de paso
        fig.add_annotation(
            x=x, y=y,
            text=str(i+1),
            showarrow=False,
            font=dict(size=20, color='white', family='Arial Black')
        )
    
    # Configurar el layout
    fig.update_layout(
        title="Flujo de Ejecución del Agente",
        title_font_size=20,
        showlegend=False,
        hovermode='closest',
        margin=dict(b=20, l=20, r=20, t=60),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='rgba(0,0,0,0)',
        height=300,
        xaxis_range=[-0.5, 3.5],
        yaxis_range=[-0.3, 0.3]
    )
    
    return fig

# Sidebar para configuración
with st.sidebar:
    st.markdown('<h2 style="color: white;">⚙️ Configuración</h2>', unsafe_allow_html=True)
    
    # Verificar credenciales
    telegram_token = get_config("TELEGRAM_BOT_TOKEN")
    telegram_chat_id = get_config("TELEGRAM_CHAT_ID")
    gmail_email = get_config("GMAIL_EMAIL")
    gmail_password = get_config("GMAIL_PASSWORD")
    gemini_api_key = get_config("GEMINI_API_KEY")
    
    # Mostrar estado de credenciales
    st.markdown('<h3 style="color: white;">Estado de Credenciales</h3>', unsafe_allow_html=True)
    
    credenciales_ok = True
    
    if telegram_token:
        st.markdown('<p style="color: #90EE90;">✅ <strong>Telegram Token</strong></p>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #FFB6C1;">❌ <strong>Telegram Token faltante</strong></p>', unsafe_allow_html=True)
        credenciales_ok = False
        
    if telegram_chat_id:
        st.markdown('<p style="color: #90EE90;">✅ <strong>Telegram Chat ID</strong></p>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #FFB6C1;">❌ <strong>Telegram Chat ID faltante</strong></p>', unsafe_allow_html=True)
        credenciales_ok = False
        
    if gmail_email:
        st.markdown('<p style="color: #90EE90;">✅ <strong>Gmail Email</strong></p>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #FFB6C1;">❌ <strong>Gmail Email faltante</strong></p>', unsafe_allow_html=True)
        credenciales_ok = False
        
    if gmail_password:
        st.markdown('<p style="color: #90EE90;">✅ <strong>Gmail Password</strong></p>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #FFB6C1;">❌ <strong>Gmail Password faltante</strong></p>', unsafe_allow_html=True)
        credenciales_ok = False
        
    if gemini_api_key:
        st.markdown('<p style="color: #90EE90;">✅ <strong>Gemini API Key</strong></p>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #FFB6C1;">❌ <strong>Gemini API Key faltante</strong></p>', unsafe_allow_html=True)
        credenciales_ok = False
    
    st.divider()
    
    if not credenciales_ok:
        st.markdown('<p style="color: #FFD700;">⚠️ <strong>Configura las credenciales en el archivo `.env`</strong></p>', unsafe_allow_html=True)
        if st.button("📖 Ver Instrucciones"):
            st.session_state.mostrar_instrucciones = True
    
    st.divider()
    st.markdown('<h3 style="color: white;">🎯 Modo de Operación</h3>', unsafe_allow_html=True)
    modo = st.radio(
        "Selecciona el modo:",
        ["🧪 Demo (Simulación)", "🚀 Producción (Real)"],
        help="Demo no consume APIs reales"
    )
    
    es_demo = modo.startswith("🧪")

# Estado de la sesión
if 'ejecucion_activa' not in st.session_state:
    st.session_state.ejecucion_activa = False
if 'paso_actual' not in st.session_state:
    st.session_state.paso_actual = 0
if 'pasos_completados' not in st.session_state:
    st.session_state.pasos_completados = []
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'mostrar_instrucciones' not in st.session_state:
    st.session_state.mostrar_instrucciones = False

# Mostrar instrucciones si se solicitaron
if st.session_state.mostrar_instrucciones:
    st.markdown("📖 **Revisa el archivo `INSTRUCCIONES_CREDENCIALES.md` para obtener las credenciales**")
    if st.button("✅ Entendido"):
        st.session_state.mostrar_instrucciones = False
        st.rerun()

# Área principal
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Visualización del Flujo")
    
    # Crear y mostrar el diagrama
    diagrama = crear_diagrama_flujo(
        estado_actual=st.session_state.paso_actual,
        estados_completados=st.session_state.pasos_completados
    )
    st.plotly_chart(diagrama, use_container_width=True)

with col2:
    st.subheader("🎮 Control")
    
    if not st.session_state.ejecucion_activa:
        if st.button("▶️ Iniciar Agente", type="primary", use_container_width=True):
            if es_demo or credenciales_ok:
                st.session_state.ejecucion_activa = True
                st.session_state.paso_actual = 0
                st.session_state.pasos_completados = []
                st.session_state.logs = []
                st.rerun()
            else:
                st.error("❌ Configura las credenciales primero")
    else:
        if st.button("⏹️ Detener", type="secondary", use_container_width=True):
            st.session_state.ejecucion_activa = False
            st.rerun()
    
    st.divider()
    
    # Estadísticas
    st.metric("Paso Actual", f"{st.session_state.paso_actual + 1}/4")
    st.metric("Completados", f"{len(st.session_state.pasos_completados)}/4")
    
    if len(st.session_state.pasos_completados) == 4:
        st.success("✅ ¡Flujo Completado!")

# Panel de logs
st.subheader("📝 Registro de Actividad")

# Contenedor de logs con scroll
log_container = st.container()

with log_container:
    if not st.session_state.logs:
        st.markdown("👋 **Esperando inicio del agente...**")
    else:
        for log in reversed(st.session_state.logs[-10:]):  # Mostrar últimos 10
            timestamp = log.get("timestamp", "")
            tipo = log.get("tipo", "info")
            mensaje = log.get("mensaje", "")
            
            if tipo == "success":
                st.markdown(f'<div class="status-box success-box"><strong style="color:#155724">✅ {timestamp}</strong> - <span style="color:#155724">{mensaje}</span></div>', unsafe_allow_html=True)
            elif tipo == "error":
                st.markdown(f'<div class="status-box error-box"><strong style="color:#721c24">❌ {timestamp}</strong> - <span style="color:#721c24">{mensaje}</span></div>', unsafe_allow_html=True)
            elif tipo == "warning":
                st.markdown(f'<div class="status-box warning-box"><strong style="color:#856404">⚠️ {timestamp}</strong> - <span style="color:#856404">{mensaje}</span></div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="status-box info-box"><strong style="color:#0c5460">ℹ️ {timestamp}</strong> - <span style="color:#0c5460">{mensaje}</span></div>', unsafe_allow_html=True)

# Ejecutar el flujo si está activo
if st.session_state.ejecucion_activa:
    
    def agregar_log(mensaje, tipo="info"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.logs.append({
            "timestamp": timestamp,
            "tipo": tipo,
            "mensaje": mensaje
        })
    
    # Simulación del flujo
    if st.session_state.paso_actual < 4:
        
        # Paso 0: Telegram Bot recibe mensaje
        if st.session_state.paso_actual == 0 and 0 not in st.session_state.pasos_completados:
            with st.spinner("📱 Recibiendo mensaje de Telegram..."):
                time.sleep(2)
                agregar_log("Mensaje recibido del usuario vía Telegram", "success")
                agregar_log("Contenido: 'Resume mis correos importantes del día'", "info")
                st.session_state.pasos_completados.append(0)
                st.session_state.paso_actual = 1
                st.rerun()
        
        # Paso 1: IA procesa y busca
        elif st.session_state.paso_actual == 1 and 1 not in st.session_state.pasos_completados:
            with st.spinner("🧠 Procesando con IA (Gemini)..."):
                time.sleep(3)
                agregar_log("Interpretando solicitud con Gemini AI", "info")
                agregar_log("Acción identificada: Consultar correos de Gmail", "success")
                agregar_log("Generando búsqueda: emails importantes de hoy", "info")
                st.session_state.pasos_completados.append(1)
                st.session_state.paso_actual = 2
                st.rerun()
        
        # Paso 2: Gmail consulta
        elif st.session_state.paso_actual == 2 and 2 not in st.session_state.pasos_completados:
            with st.spinner("📧 Consultando Gmail..."):
                time.sleep(2)
                agregar_log("Conectando con Gmail API", "info")
                agregar_log("Encontrados 3 correos importantes", "success")
                agregar_log("Generando resumen con IA", "info")
                st.session_state.pasos_completados.append(2)
                st.session_state.paso_actual = 3
                st.rerun()
        
        # Paso 3: Telegram Bot envía respuesta
        elif st.session_state.paso_actual == 3 and 3 not in st.session_state.pasos_completados:
            with st.spinner("📱 Enviando respuesta a Telegram..."):
                time.sleep(2)
                agregar_log("Enviando resumen al usuario", "success")
                agregar_log("✅ Código de verificación: AGT-2024-XYZ", "success")
                st.session_state.pasos_completados.append(3)
                st.session_state.paso_actual = 4
                st.session_state.ejecucion_activa = False
                st.rerun()

# Footer
st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**🎓 Actividad Integradora**")
with col2:
    st.markdown("**🤖 Agentes IA**")
with col3:
    st.markdown("**📅 2026**")
