# Pokédex de Datos

Análisis de los **1.025 Pokémon de las generaciones I a IX** utilizando Python, SQL y Streamlit.

Proyecto desarrollado como prueba técnica de Navidad del bootcamp de Análisis de Datos e Inteligencia Artificial. El objetivo es trabajar con datos reales de una API, prepararlos para su análisis y presentar los resultados en una aplicación interactiva.

![Vista principal de la Pokédex](docs/img/pokedex.png.png)

## Objetivos

- Extraer información de una API REST y construir un conjunto de datos propio.
- Limpiar y validar los datos con Pandas.
- Almacenar la información en SQLite y resolver preguntas mediante SQL.
- Analizar y visualizar las características de los Pokémon.
- Crear una aplicación interactiva para explorar los datos y consultar los resultados.

## Datos

La fuente de información es [PokéAPI](https://pokeapi.co/), utilizando los recursos `pokemon` y `pokemon-species`.

El dataset final contiene **1.025 registros y 25 columnas**, con un registro por Pokémon y sin duplicados. Incluye información sobre:

| Grupo | Variables |
| --- | --- |
| Identificación | ID, nombre, tipos y generación |
| Estadísticas base | PS, ataque, defensa, ataque especial, defensa especial y velocidad |
| Características | Altura en metros, peso en kilogramos y suma de estadísticas base |
| Clasificación | Legendario, mítico, color y hábitat |
| Otros datos | Ratio de captura, felicidad base, porcentaje de hembras, evolución anterior, imagen y descripción |

Los datos preparados se encuentran en [pokemon.csv](data/pokemon.csv) y en la base de datos [pokemon.db](data/pokemon.db). Algunos campos pueden contener valores nulos cuando no están disponibles o no son aplicables.

## Tecnologías utilizadas

- **Python** y Jupyter Notebook: desarrollo y análisis.
- **Requests**: extracción de datos de PokéAPI.
- **Pandas**: transformación, limpieza y análisis de datos.
- **SQLite / SQL**: almacenamiento y consultas.
- **Matplotlib y Plotly**: gráficos y visualización.
- **Streamlit y CSS**: aplicación web e interfaz.

## Desarrollo por fases

| Fase | Notebook | Trabajo realizado |
| --- | --- | --- |
| A | [01_descarga.ipynb](notebooks/01_descarga.ipynb) | Descarga de información desde PokéAPI. |
| B | [02_limpieza.ipynb](notebooks/02_limpieza.ipynb) | Limpieza, validación y preparación del CSV. |
| C | [03_base_de_datos.ipynb](notebooks/03_base_de_datos.ipynb) | Creación de la base de datos SQLite y consultas SQL. |
| D | [04_analisis.ipynb](notebooks/04_analisis.ipynb) | Resolución de las diez preguntas de análisis de la prueba técnica. |
| E | [app.py](app.py) | Desarrollo de la Pokédex interactiva en Streamlit. |

El [enunciado de la prueba técnica](docs/enunciado.pdf) está disponible en la carpeta de documentación.

## Principales resultados

- **Agua** es el tipo más frecuente y **Hielo** el menos frecuente, considerando los tipos principales y secundarios.
- **Dragón** presenta la mayor media de estadísticas base totales incluso al excluir los Pokémon legendarios y míticos.
- La **novena generación** presenta la mayor media de estadísticas base totales.

La potencia total se calcula sumando las seis estadísticas base. Es una medida descriptiva y no representa necesariamente el rendimiento de un Pokémon en combate. Los Pokémon de doble tipo se cuentan en ambos grupos en los análisis por tipo.

## Aplicación Streamlit

La aplicación está dividida en dos secciones:

- **Pokédex:** buscador por nombre, filtros por tipo, generación, legendarios y míticos, y listado paginado de Pokémon. Cada Pokémon tiene una ficha con su imagen, estadísticas, altura, peso y evolución anterior.
- **Análisis:** gráficos para comparar los tipos más frecuentes, la potencia media por tipo y las estadísticas medias por generación.

### Ficha individual

![Ficha individual de un Pokémon](docs/img/ficha.png.png)

### Visualización de resultados

![Gráficos de análisis](docs/img/analisis.png.png)

## Estructura del proyecto

```text
pokedex-de-datos/
├── .streamlit/
├── data/
│   ├── pokemon.csv
│   └── pokemon.db
├── docs/
│   ├── enunciado.pdf
│   └── img/
├── notebooks/
│   ├── 01_descarga.ipynb
│   ├── 02_limpieza.ipynb
│   ├── 03_base_de_datos.ipynb
│   └── 04_analisis.ipynb
├── app.py
├── estilos.css
├── requirements.txt
└── README.md
```

## Instalación y ejecución

Es necesario tener Python 3 y Git instalados.

1. Clonar el repositorio y acceder a su carpeta:

   ```bash
   git clone https://github.com/benialcala1998-dot/pokedex-de-datos.git
   cd pokedex-de-datos
   ```

2. Instalar las dependencias (preferiblemente en un entorno virtual):

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Ejecutar la aplicación desde la raíz del proyecto:

   ```bash
   python -m streamlit run app.py
   ```

4. Abrir la dirección indicada por Streamlit en el navegador (normalmente `http://localhost:8501`).

No es necesario volver a descargar los datos de PokéAPI para ejecutar la aplicación: se utiliza la base SQLite incluida en el repositorio. Las imágenes externas pueden requerir conexión a Internet.

Para reproducir el análisis completo, abrir los notebooks con Jupyter o VS Code y ejecutarlos en orden del 01 al 04. La fase de descarga necesita conexión a Internet.

## Próximos pasos

- Publicar la aplicación en Streamlit Community Cloud.
- Incorporar al repositorio el informe de Power BI cuando esté finalizado.

## Autor

**Benito Peña Alcalá** — Bootcamp de Análisis de Datos e Inteligencia Artificial.

[Perfil de GitHub](https://github.com/benialcala1998-dot)

Proyecto educativo no oficial. Los datos e imágenes proceden de PokéAPI; Pokémon pertenece a sus respectivos titulares.
