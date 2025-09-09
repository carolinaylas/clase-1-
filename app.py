import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Agenda de Reunión", page_icon="📅")

st.title("📅 Agenda de Reunión")
st.write("Programa tu cita de manera rápida y sencilla.")

# Guardar en sesión una sola cita
if "cita" not in st.session_state:
    st.session_state.cita = None

# Formulario para programar la cita
st.subheader("➕ Programar una cita")
with st.form("form_cita"):
    titulo = st.text_input("Título de la cita")
    fecha = st.date_input("Fecha")
    hora = st.time_input("Hora")
    submit = st.form_submit_button("Guardar cita")

    if submit and titulo:
        st.session_state.cita = {
            "titulo": titulo,
            "fecha": fecha,
            "hora": hora
        }
        st.success("✅ Cita programada correctamente")

# Mostrar la cita guardada
st.subheader("📋 Cita programada")
if st.session_state.cita:
    cita = st.session_state.cita
    fecha_hora = datetime.combine(cita["fecha"], cita["hora"])
    st.write(f"**Título:** {cita['titulo']}")
    st.write(f"**Fecha y hora:** {fecha_hora.strftime('%d/%m/%Y %H:%M')}")
else:
    st.info("No tienes ninguna cita programada aún.")
