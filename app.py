import numpy as np
import streamlit as st
import pandas as pd
import plotly.express as px


# Configuración de la página 

st.set_page_config(page_title="Simulador de Inversión", layout="wide", page_icon= "📈" )

st.title("💰 Simulador de Inversión (Interés Compuesto)", text_alignment="center")
st.markdown("""
Esta herramienta te permite simular cómo crecería tu inversión con el tiempo
según diferentes tasas de rendimiento anual.
""", text_alignment="center")


# --------- SIDEBAR: INPUTS ----------

st.sidebar.header("Parámetros de inversión")

inversion_inicial = st.sidebar.number_input(
    "Inversión inicial (€): ", min_value= 50, max_value=2000, step=50
)

rendimiento = st.sidebar.slider(
    "Rendimiento anual (%): ", min_value=1, max_value=10, value=7
)

años = st.sidebar.slider(
    "Años de inversión: ", min_value=1, max_value=50, value=10 
)

# --------- CÁLCULOS ---------- 

años_lista = list(range(años + 1))
valores = []
capital = inversion_inicial
for año in años_lista:
    valores.append(capital)
    capital = capital * ( 1 +  rendimiento / 100 )

df = pd.DataFrame({
    "Año": años_lista,
    "Valor de la inversión (€)": valores
})

# --------- VISUALIZACIONES ----------




st.subheader("📈 Crecimiento de la inversión")
fig_line = px.line(
    df,
    x="Año",
    y="Valor de la inversión (€)",
    title="Evolución del capital con interés compuesto"
)
st.plotly_chart(fig_line, use_container_width=True)




# --------- RESULTADOS CLAVE ----------

st.subheader("📌 Resultados clave")

col_3, col_4, col_5  = st.columns(3)

with col_3:
    st.metric("Inversión inicial (€)", f'{inversion_inicial:,.0f}€')

    
with col_4:
    st.metric("Valor final (€)", f"{valores[-1]:,.0f}€")

with col_5:
    ganancia = valores[-1] - inversion_inicial
    st.metric("Ganancia total (€)", f"{ganancia:,.0f}€")



st.subheader("Tabla de ganancias", text_alignment="center")
st.dataframe(df)