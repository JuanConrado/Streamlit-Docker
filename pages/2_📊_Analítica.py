import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

st.header("📊 Analítica descriptiva e interactiva")

df = pd.read_csv("data/finanzas_hogar.csv")

st.sidebar.subheader("🔎 Filtros — Analítica")
deptos = ["Todos"] + sorted(df["Departamento"].unique().tolist())
depto_sel = st.sidebar.selectbox("Departamento", deptos, index=0)

top_n = st.sidebar.slider("Top N (por ahorro promedio)", 5, 25, 10, 1)

if depto_sel != "Todos":
    dff = df[df["Departamento"] == depto_sel].copy()
else:
    dff = df.copy()

# KPIs con unidades 
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Ingreso mensual promedio", f"${dff['Ingreso_Mensual'].mean():,.0f} COP")
with col2:
    st.metric("Ahorro mensual promedio", f"${dff['Ahorro_Mensual'].mean():,.0f} COP")
with col3:
    pct_pos = (dff["Ahorro_Mensual"] > 0).mean() * 100
    st.metric("% hogares con ahorro positivo", f"{pct_pos:.1f}%")

st.divider()

#Gráfico 1: Barras por departamento (ahorro promedio)
rank = (df.groupby("Departamento", as_index=False)["Ahorro_Mensual"]
          .mean().rename(columns={"Ahorro_Mensual":"Ahorro_Prom"}))
rank = rank.sort_values("Ahorro_Prom", ascending=False).head(top_n)

fig_bar = px.bar(
    rank, x="Departamento", y="Ahorro_Prom",
    text="Ahorro_Prom", color="Ahorro_Prom",
    color_continuous_scale="YlOrRd",
    title=f"Top {top_n} — Ahorro mensual promedio por departamento (COP)"
)
fig_bar.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
fig_bar.update_layout(xaxis_title=None, yaxis_title="COP", template="plotly_white")
st.plotly_chart(fig_bar, use_container_width=True)

# Gráfico 2: Dispersión ingreso vs ahorro
fig_sc = px.scatter(
    dff, x="Ingreso_Mensual", y="Ahorro_Mensual",
    color="Departamento", opacity=0.8,
    title=f"Ingreso vs Ahorro — {depto_sel}",
    labels={"Ingreso_Mensual":"Ingreso (COP)", "Ahorro_Mensual":"Ahorro (COP)"}
)
fig_sc.update_layout(template="plotly_white")
st.plotly_chart(fig_sc, use_container_width=True)

#Gráfico 3: Histograma con matplotlib 
st.subheader("Distribución de ahorro (matplotlib)")
fig, ax = plt.subplots(figsize=(6,3))
ax.hist(dff["Ahorro_Mensual"], bins=15)
ax.set_xlabel("Ahorro (COP)")
ax.set_ylabel("Frecuencia")
ax.set_title(f"Histograma de Ahorro — {depto_sel}")
st.pyplot(fig, use_container_width=True)

st.divider()
st.subheader("Tabla filtrada")
st.dataframe(dff.sort_values("Ahorro_Mensual", ascending=False), use_container_width=True)

# Narrativa automática           
top = df.nlargest(2, "Ahorro_Mensual")
low = df.nsmallest(2, "Ahorro_Mensual")
prom = df["Ahorro_Mensual"].mean()

st.markdown(f"""
**Hallazgos automáticos:**
- Mayor ahorro (obs): **{top.iloc[0]['Departamento']}** — ${top.iloc[0]['Ahorro_Mensual']:,.0f}  
- Segundo mayor: **{top.iloc[1]['Departamento']}** — ${top.iloc[1]['Ahorro_Mensual']:,.0f}  
- Mínimo: **{low.iloc[0]['Departamento']}** — ${low.iloc[0]['Ahorro_Mensual']:,.0f}  
- Segundo mínimo: **{low.iloc[1]['Departamento']}** — ${low.iloc[1]['Ahorro_Mensual']:,.0f}  
- **Promedio nacional:** ${prom:,.0f} COP

**Consistencia:** Los KPIs, gráficos y tabla usan **la misma fuente** y variables.
""")
