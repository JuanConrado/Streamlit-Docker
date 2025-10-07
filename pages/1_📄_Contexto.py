import streamlit as st
import pandas as pd

st.header("📄 Contexto de los datos")

st.markdown("""
**Fuente:** `data/finanzas_hogar.csv`  
Columnas principales:
- `Departamento` (nombre del departamento)
- `Latitud`, `Longitud` (coordenadas)
- `Ingreso_Mensual`, `Gasto_Alimentacion`, `Gasto_Educacion`, `Ahorro_Mensual`

**Objetivo del tablero:**  
Entender **ingresos**, **gastos** y **ahorro** de los hogares por departamento; comparar regiones, ver distribución y ubicar observaciones en el mapa.
""")

df = pd.read_csv("data/finanzas_hogar.csv")
st.subheader("Vista rápida de la base")
st.dataframe(df.head(10), use_container_width=True)

st.markdown("""
**Notas:**
- Unidades en **COP** (pesos colombianos).
- El mapa usa `Latitud`/`Longitud`; la analítica resume por `Departamento`.
""")
