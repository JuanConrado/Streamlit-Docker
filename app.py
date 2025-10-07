import streamlit as st

st.set_page_config(
    page_title="Finanzas del Hogar — Colombia",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Finanzas del Hogar — Colombia")
st.markdown("""
Bienvenido. Este dashboard multipágina usa **Streamlit** + **Plotly** + **Folium**:
- Sidebar con navegación
- 3 páginas: **Contexto**, **Analítica**, **Mapa**
- KPIs con **unidades** (COP), filtros coherentes y narrativa automática
- Mapa interactivo con **folium** y **clic → actualiza tabla**

Usa el menú de la izquierda pa’ moverte entre las páginas.
""")
