import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Vehicle Ads Dashboard", layout="wide")

st.header("🚗 Vehicle Ads Dashboard")
st.write("Mini dashboard para explorar anuncios de autos (Streamlit + Plotly).")

# Cargar datos
df = pd.read_csv("vehicles_us.csv")

# Checkboxes para gráficos
build_hist = st.checkbox("Construir histograma (odometer)")
if build_hist:
    st.write("📊 Creación de un histograma para el conjunto de datos de anuncios de venta de coches")
    fig = px.histogram(df, x="odometer", nbins=50, title="Distribución del odómetro")
    st.plotly_chart(fig, use_container_width=True)

build_scatter = st.checkbox("Construir gráfico de dispersión")
if build_scatter:
    st.write("🟣 Scatter: price vs odometer")
    fig = px.scatter(df, x="odometer", y="price", opacity=0.4, title="Relación entre odómetro y precio")
    st.plotly_chart(fig, use_container_width=True)