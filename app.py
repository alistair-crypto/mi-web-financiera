import streamlit as st

st.set_page_config(page_title="Finanzas con Estilo", page_icon="⚖️")

st.title("⚖️ Equilibrio Financiero")
st.subheader("La herramienta para dueños de negocios")

# Simulador simple
monto = st.number_input("Monto a invertir ($)", value=1000)
tasa = st.slider("Tasa de interés anual (%)", 1, 20, 10)
tiempo = st.number_input("Años", value=5)

ganancia = monto * (tasa/100) * tiempo
st.write(f"### Tu ganancia estimada sería de: ${ganancia:,.2f}")

st.markdown("---")
st.write("🚀 **¿Quieres aprender a crear esto y venderlo en Hotmart?**")
if st.button("VER CURSO COMPLETO"):
    st.write("Aquí irá tu link de Hotmart pronto.")