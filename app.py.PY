import streamlit as st
import pandas as pd

st.title("⚖️ Gestión de Impagos - Abogados")

# Datos de ejemplo
datos = [
    {"Cliente": "Roberto García", "Monto": 300, "Vencimiento": "2026-03-15", "Estado": "Crítico"},
    {"Cliente": "Juan Pérez", "Monto": 500, "Vencimiento": "2026-04-01", "Estado": "Aviso"},
    {"Cliente": "Ana Silva", "Monto": 1200, "Vencimiento": "2026-04-10", "Estado": "Al día"}
]

df = pd.DataFrame(datos)

# Resumen superior
col1, col2 = st.columns(2)
col1.metric("Total en Mora", "800€", "🔴")
col2.metric("Pendiente de Cobro", "1200€", "🟡")

st.write("### Listado de Expedientes y Pagos")
st.table(df)

if st.button('🚀 Ejecutar Recordatorios Automáticos de Hoy'):
    st.success("Enviando avisos a Juan Pérez y Roberto García...")import stripe
stripe.api_key = "tu_llave_secreta"

def crear_enlace_pago(monto, cliente_nombre):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'eur',
                'product_data': {'name': f'Honorarios Legales - {cliente_nombre}'},
                'unit_amount': monto * 100, # Stripe usa céntimos
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url='https://tu-app.com/gracias',
    )
    return session.urlimport streamlit as st
from datetime import datetime, timedelta

# Configuración de la página
st.set_page_config(page_title="Gestor de Impagos Jurídicos", page_icon="⚖️")

st.title("⚖️ Nuevo Encargo Profesional")
st.subheader("Configura el escudo contra impagos")

with st.form("alta_caso"):
    st.write("### 👤 Datos del Cliente")
    col1, col2 = st.columns(2)
    with col1:
        nombre = st.text_input("Nombre Completo / Razón Social")
        nif = st.text_input("DNI / NIF")
    with col2:
        email = st.text_input("Email para notificaciones")
        telefono = st.text_input("WhatsApp (para recordatorios)")

    st.write("### 📑 Detalles del Asunto")
    asunto = st.text_input("Título del Expediente (ej: Divorcio Contencioso)")
    honorarios = st.number_input("Honorarios Totales (€)", min_value=0, value=1000)
    
    st.write("### 💳 Estrategia de Cobro")
    c1, c2 = st.columns(2)
    with c1:
        provision = st.slider("% Provisión de fondos inicial", 0, 100, 30)
        monto_provision = (honorarios * provision) / 100
    with c2:
        dias_vencimiento = st.number_input("Días para pagar la provisión", value=5)
        fecha_limite = datetime.now() + timedelta(days=dias_vencimiento)

    # Botón de acción
    enviar = st.form_submit_button("Generar Contrato y Bloquear Caso")

if enviar:
    st.success(f"✅ ¡Expediente '{asunto}' creado con éxito!")
    
    st.info(f"""
    **Próximos pasos automáticos:**
    1. Se ha generado la Hoja de Encargo por **{honorarios}€**.
    2. Se ha enviado un email a **{email}** para firma digital.
    3. El sistema espera el pago de **{monto_provision}€** antes del **{fecha_limite.strftime('%d/%m/%Y')}**.
    4. Si no hay pago ese día, recibirás una alerta en tu Dashboard.
    """)