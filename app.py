import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="Pokédex de Datos", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

with open("estilos.css", encoding="utf-8") as archivo:
    st.markdown(f"<style>{archivo.read()}</style>", unsafe_allow_html=True)

@st.cache_data
def cargar_datos():
    conexion = sqlite3.connect("data/pokemon.db")
    df = pd.read_sql_query("SELECT * FROM pokemon", conexion)
    conexion.close()
    return df

df = cargar_datos()
if "vista_ficha" not in st.session_state:
    st.session_state["vista_ficha"] = False
def reiniciar_vista():
    st.session_state["vista_ficha"] = False
    st.session_state["pagina_guardada"] = 1
    st.session_state["selector_pagina"] = 1    
colores_tipos = {
    "Normal": "gray",
    "Fuego": "red",
    "Agua": "blue",
    "Planta": "green",
    "Eléctrico": "yellow",
    "Hielo": "blue",
    "Lucha": "orange",
    "Veneno": "violet",
    "Tierra": "orange",
    "Volador": "blue",
    "Psíquico": "violet",
    "Bicho": "green",
    "Roca": "orange",
    "Fantasma": "violet",
    "Dragón": "violet",
    "Siniestro": "gray",
    "Acero": "gray",
    "Hada": "violet"
}

st.markdown("""
<div class="cabecera-pokedex">
    <span>DATA EXPLORER · GENERACIONES I–IX</span>
    <h1>⚡ Pokédex de Datos</h1>
    <p>Descubre, explora y analiza el universo Pokémon.</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(key="indicador_pokemon"):
        st.metric("Pokémon", len(df), border=True)

with col2:
    with st.container(key="indicador_generaciones"):
        st.metric("Generaciones", df["generacion"].nunique(), border=True)

with col3:
    with st.container(key="indicador_legendarios"):
        st.metric("Legendarios", df["legendario"].sum(), border=True)

with col4:
    with st.container(key="indicador_miticos"):
        st.metric("Míticos", df["mitico"].sum(), border=True)
st.divider()

seccion = st.sidebar.radio("Menú", ["Pokédex", "Análisis"])

if seccion == "Pokédex":
    st.sidebar.header("Filtros")

    busqueda = st.sidebar.text_input("Buscar por nombre", on_change=reiniciar_vista)
    
    tipos = pd.concat([df["tipo_1"], df["tipo_2"]]).dropna().unique()
    tipo = st.sidebar.selectbox("Tipo", ["Todos"] + sorted(tipos), on_change=reiniciar_vista)
    generacion = st.sidebar.selectbox("Generación", ["Todas"] + list(range(1, 10)), on_change=reiniciar_vista)
    legendario = st.sidebar.selectbox("Legendario", ["Todos", "Sí", "No"], on_change=reiniciar_vista)
    mitico = st.sidebar.selectbox("Mítico", ["Todos", "Sí", "No"], on_change=reiniciar_vista)
    
    df_filtrado = df.copy()
    
    if busqueda:
        df_filtrado = df_filtrado[df_filtrado["nombre"].str.contains(busqueda, case=False, regex=False)]
    
    if tipo != "Todos":
        df_filtrado = df_filtrado[(df_filtrado["tipo_1"] == tipo) | (df_filtrado["tipo_2"] == tipo)]
    
    if generacion != "Todas":
        df_filtrado = df_filtrado[df_filtrado["generacion"] == generacion]
    
    if legendario == "Sí":
        df_filtrado = df_filtrado[df_filtrado["legendario"] == 1]
    
    if legendario == "No":
        df_filtrado = df_filtrado[df_filtrado["legendario"] == 0]

    if mitico == "Sí":
        df_filtrado = df_filtrado[df_filtrado["mitico"] == 1]
    
    if mitico == "No":
        df_filtrado = df_filtrado[df_filtrado["mitico"] == 0]

    if not st.session_state["vista_ficha"]:
        st.write("Pokémon encontrados:", len(df_filtrado))

        if df_filtrado.empty:
            st.warning("No se han encontrado Pokémon.")

        else:
            pokemon_por_pagina = 20
            total_paginas = (len(df_filtrado) - 1) // pokemon_por_pagina + 1

            col_pagina, col_info = st.columns([1, 3])

            with col_pagina:
                pagina = st.number_input("Página", min_value=1, max_value=total_paginas, value=min(st.session_state.get("pagina_guardada", 1), total_paginas), step=1, key="selector_pagina")
                st.session_state["pagina_guardada"] = pagina
            with col_info:
                st.caption(f"Página {pagina} de {total_paginas} · 20 Pokémon por página")

            inicio = (pagina - 1) * pokemon_por_pagina
            fin = inicio + pokemon_por_pagina

            pokemon_pagina = df_filtrado.iloc[inicio:fin]

            columnas = st.columns(4)

            for posicion, (_, pokemon) in enumerate(pokemon_pagina.iterrows()):
                with columnas[posicion % 4]:
                    with st.container(border=True, key=f'tarjeta_{colores_tipos.get(pokemon["tipo_1"], "gray")}_{pokemon["id"]}'):           
                        st.image(pokemon["imagen"])
                        st.subheader(pokemon["nombre"])
                        st.write(f'#{pokemon["id"]:04d}')

                        col_tipo1, col_tipo2 = st.columns(2)

                        with col_tipo1:
                            st.badge(pokemon["tipo_1"], color=colores_tipos.get(pokemon["tipo_1"], "gray"))

                        with col_tipo2:
                            if pd.notna(pokemon["tipo_2"]):
                                st.badge(pokemon["tipo_2"], color=colores_tipos.get(pokemon["tipo_2"], "gray"))

                        st.write(f'**Poder total:** {pokemon["total"]}')
                        st.progress(float(pokemon["total"] / df["total"].max()))                        

                        if st.button("Ver ficha", key=f'ficha_{pokemon["id"]}', use_container_width=True):
                            st.session_state["pokemon_elegido"] = pokemon["nombre"]
                            st.session_state["vista_ficha"] = True
                            st.rerun()
    if not st.session_state["vista_ficha"]:
        st.stop()

    if st.button("← Volver a la Pokédex"):
        st.session_state["vista_ficha"] = False
        st.rerun()

    st.divider()
    st.header("Ficha Pokémon")
    
    nombre_elegido = st.session_state["pokemon_elegido"]
    pokemon = df[df["nombre"] == nombre_elegido].iloc[0]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.image(pokemon["imagen"])
    
    with col2:
        st.title(pokemon["nombre"])
        st.badge(pokemon["tipo_1"], color=colores_tipos.get(pokemon["tipo_1"], "gray"))
        if pd.notna(pokemon["tipo_2"]):
            st.badge(pokemon["tipo_2"], color=colores_tipos.get(pokemon["tipo_2"], "gray"))
        st.write("Generación:", pokemon["generacion"])
        col_altura, col_peso, col_total = st.columns(3)
        col_altura.metric("Altura", f'{pokemon["altura_m"]} m', border=True)
        col_peso.metric("Peso", f'{pokemon["peso_kg"]} kg', border=True)
        col_total.metric("Total", pokemon["total"], border=True)
        st.write(pokemon["descripcion"])
    
        if pd.notna(pokemon["evoluciona_de"]):
            anterior = df[df["id"] == pokemon["evoluciona_de"]].iloc[0]
            st.write("Evoluciona de:", anterior["nombre"])
        else:
            st.write("No tiene evolución anterior")
    
    st.subheader("Estadísticas base")
    
    estadisticas = pokemon[["ps", "ataque", "defensa", "at_esp", "def_esp", "velocidad"]].astype(int)
    
    estadisticas.index = ["PS", "Ataque", "Defensa", "Ataque especial", "Defensa especial", "Velocidad"]
    st.bar_chart(estadisticas, horizontal=True, color="#DC2626", sort=False)

if seccion == "Análisis":
    st.header("Análisis de los Pokémon")

    tipos = pd.concat([df["tipo_1"], df["tipo_2"]])
    cantidad_tipos = tipos.value_counts()

    st.subheader("Agua es el tipo más común y Hielo el menos frecuente")
    fig = px.bar(x=cantidad_tipos.index, y=cantidad_tipos.values, color=cantidad_tipos.index, text=cantidad_tipos.values, labels={"x": "Tipo Pokémon", "y": "Cantidad"}, color_discrete_map=colores_tipos)
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig)
    st.subheader("Dragón sigue siendo el tipo más fuerte sin legendarios ni míticos")

    tipos_1 = df[["tipo_1", "total", "legendario", "mitico"]].rename(columns={"tipo_1": "tipo"})
    tipos_2 = df[["tipo_2", "total", "legendario", "mitico"]].rename(columns={"tipo_2": "tipo"})

    datos_tipos = pd.concat([tipos_1, tipos_2]).dropna(subset=["tipo"])

    tipos_normales = datos_tipos[(datos_tipos["legendario"] == 0) & (datos_tipos["mitico"] == 0)]

    media_tipos = tipos_normales.groupby("tipo")["total"].mean().sort_values(ascending=False)

    fig = px.bar(x=media_tipos.index, y=media_tipos.values, color=media_tipos.index, text=media_tipos.round(2).values, labels={"x": "Tipo Pokémon", "y": "Potencia media"}, color_discrete_map=colores_tipos)
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig)

    st.divider()

    st.subheader("La novena generación tiene la mayor media de estadísticas")

    media_generaciones = df.groupby("generacion")["total"].mean()

    fig = px.line(x=media_generaciones.index, y=media_generaciones.values, markers=True, text=media_generaciones.round(2).values, labels={"x": "Generación", "y": "Potencia media"})
    fig.update_traces(line_color="#EF4444", line_width=3, marker_size=10, textposition="top center")
    fig.update_layout(xaxis=dict(dtick=1))
    st.plotly_chart(fig)