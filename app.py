import numpy as np
import streamlit as st
import pandas as pd
import plotly.express as px

from calculos import calcular_evolucion
from formato import formato_eur

# Alineación de texto compartida por título, markdown y subtítulos (P1).
TEXT_ALIGNMENT = "center"

# Color de marca usado en el gráfico de evolución (P4).
COLOR_MARCA = "#1f77b4"

# Configuración de la página

st.set_page_config(page_title="Simulador de Inversión", layout="wide", page_icon= "📈" )

st.title("💰 Simulador de Inversión (Interés Compuesto)", text_alignment=TEXT_ALIGNMENT)
st.markdown("""
Esta herramienta te permite simular cómo crecería tu inversión con el tiempo
según diferentes tasas de rendimiento anual.
""", text_alignment=TEXT_ALIGNMENT)


# --------- SIDEBAR: INPUTS ----------

st.sidebar.header("Parámetros de inversión")

inversion_inicial = st.sidebar.number_input(
    "Inversión inicial (€): ",
    min_value=50,
    max_value=2000,
    step=50,
    help="Cantidad de dinero con la que empiezas a invertir, en euros.",
)

rendimiento = st.sidebar.slider(
    "Rendimiento anual (%): ",
    min_value=1,
    max_value=10,
    value=7,
    help="Rentabilidad anual esperada de la inversión, en porcentaje.",
)

años = st.sidebar.slider(
    "Años de inversión: ",
    min_value=1,
    max_value=50,
    value=10,
    help="Número de años que se mantiene la inversión antes de retirarla.",
)

# --------- CÁLCULOS ---------- 

años_lista = list(range(años + 1))
valores = calcular_evolucion(inversion_inicial, rendimiento, años)

df = pd.DataFrame({
    "Año": años_lista,
    "Valor de la inversión (€)": valores
})

# --------- VISUALIZACIONES ----------


st.subheader("📈 Crecimiento de la inversión", text_alignment=TEXT_ALIGNMENT)
fig_line = px.line(
    df,
    x="Año",
    y="Valor de la inversión (€)",
    title="Evolución del capital con interés compuesto",
    color_discrete_sequence=[COLOR_MARCA],
)
fig_line.update_traces(
    hovertemplate="Año %{x}<br>Valor: %{y:,.2f} €<extra></extra>"
)
fig_line.update_layout(separators=",.")
fig_line.update_yaxes(tickformat=",.0f", ticksuffix=" €")
fig_line.add_annotation(
    x=años_lista[-1],
    y=valores[-1],
    text=formato_eur(valores[-1]),
    showarrow=True,
    arrowhead=2,
    ax=-40,
    ay=-30,
)
st.plotly_chart(fig_line, use_container_width=True)


# --------- RESULTADOS CLAVE ----------

st.subheader("📌 Resultados clave", text_alignment=TEXT_ALIGNMENT)

col_3, col_4, col_5  = st.columns(3)

with col_3:
    st.metric("Inversión inicial (€)", formato_eur(inversion_inicial))


with col_4:
    st.metric("Valor final (€)", formato_eur(valores[-1]))

with col_5:
    ganancia = valores[-1] - inversion_inicial
    st.metric("Ganancia total (€)", formato_eur(ganancia))


st.subheader("Tabla de ganancias", text_alignment=TEXT_ALIGNMENT)

df_tabla = df.copy()
df_tabla["Valor de la inversión (€)"] = df_tabla["Valor de la inversión (€)"].apply(
    formato_eur
)
st.dataframe(
    df_tabla,
    column_config={
        "Año": st.column_config.NumberColumn("Año", format="%d"),
        # NumberColumn's "euro" preset renders US-style grouping (e.g.
        # "€1,234.57"), not the EU-locale style required here, so the
        # column is preformatted with formato_eur and shown as text.
        "Valor de la inversión (€)": st.column_config.TextColumn(
            "Valor de la inversión (€)"
        ),
    },
)

st.download_button(
    label="⬇️ Descargar tabla (CSV)",
    data=df.to_csv(index=False),
    file_name="simulacion_inversion.csv",
    mime="text/csv",
    help="Descarga la tabla de resultados en formato CSV.",
)

st.caption(
    "⚠️ Simulación educativa: no incluye impuestos, comisiones ni otros costes, "
    "y no constituye asesoramiento financiero."
)