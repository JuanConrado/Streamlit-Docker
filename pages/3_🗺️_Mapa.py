import streamlit as st
import pandas as pd
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium

st.header("🗺️ Georreferenciación — Finanzas del Hogar (Folium)")

df = pd.read_csv("data/finanzas_hogar.csv")

#Filtros
st.sidebar.subheader("🔎 Filtros — Mapa")
deptos = ["Todos"] + sorted(df["Departamento"].unique().tolist())
depto_sel = st.sidebar.selectbox("Departamento", deptos, index=0)

min_ahorro, max_ahorro = int(df["Ahorro_Mensual"].min()), int(df["Ahorro_Mensual"].max())
rango = st.sidebar.slider("Rango de ahorro (COP)", min_ahorro, max_ahorro, (min_ahorro, max_ahorro), step=10000)

# Aplicar filtros
mask = (df["Ahorro_Mensual"].between(rango[0], rango[1]))
if depto_sel != "Todos":
    mask &= (df["Departamento"] == depto_sel)

dff = df[mask].copy()

#Mapa Folium
if not dff.empty:
    lat_c = dff["Latitud"].mean()
    lon_c = dff["Longitud"].mean()
else:
    lat_c, lon_c = df["Latitud"].mean(), df["Longitud"].mean()

m = folium.Map(location=[lat_c, lon_c], zoom_start=5, tiles="CartoDB positron")
cluster = MarkerCluster().add_to(m)

for i, row in dff.iterrows():
    popup = folium.Popup(
        f"<b>Depto:</b> {row['Departamento']}<br>"
        f"<b>Ingreso:</b> ${row['Ingreso_Mensual']:,.0f}<br>"
        f"<b>Ahorro:</b> ${row['Ahorro_Mensual']:,.0f}",
        max_width=300
    )
    folium.Marker(
        location=[row["Latitud"], row["Longitud"]],
        popup=popup,
        tooltip=f"{row['Departamento']} — Ahorro: ${row['Ahorro_Mensual']:,.0f}"
    ).add_to(cluster)

out = st_folium(m, height=600, width=None)

st.info("💡 **Interacción:** haz clic en un marcador para ver detalles en el popup. Abajo se actualiza la tabla según tus filtros. (Si quieres, se puede programar que un clic filtre por coordenada/vecindad).")

# Interacción básica: si hay clic, resaltar la fila más cercana 
clicked = out.get("last_object_clicked")
if clicked:
    lat, lon = clicked.get("lat"), clicked.get("lng")
    if lat is not None and lon is not None and not dff.empty:
        # Buscar el punto más cercano
        dff["_dist"] = ((dff["Latitud"]-lat)**2 + (dff["Longitud"]-lon)**2)**0.5
        nearest = dff.nsmallest(1, "_dist").drop(columns="_dist")
        st.subheader("📍 Registro más cercano al clic")
        st.dataframe(nearest, use_container_width=True)

st.subheader("📋 Tabla filtrada (según sidebar)")
st.dataframe(dff.drop(columns=["ID"]), use_container_width=True)
