
# Pokédex de Datos

Análisis de los 1.025 Pokémon de las generaciones I a IX utilizando Python, Pandas, SQL, Streamlit y Power BI.

Proyecto desarrollado como prueba técnica de Navidad del bootcamp de Análisis de Datos e Inteligencia Artificial de Upgrade Hub.

## 1. Aplicación y panel de Power BI

### Pokédex interactiva

[Acceder a la aplicación Streamlit](https://pokedex-de-datos-benito.streamlit.app)

La aplicación permite buscar Pokémon por nombre y filtrar por tipo, generación, legendarios y míticos. También incluye fichas individuales y una sección de análisis.

![Vista principal de la Pokédex](docs/img/pokedex.png)

### Ficha individual

![Ficha individual](docs/img/ficha.png)

### Análisis de datos

![Gráficos de análisis](docs/img/analisis.png)

### Power BI

Panel interactivo con tres gráficos, segmentadores por generación, tipo y legendarios, y una medida DAX para contar los Pokémon.

[Descargar archivo de Power BI](panel.pbix)

![Panel de Power BI](docs/img/panel.png)

## 2. Principales conclusiones

- **Agua es el tipo más frecuente**, con 154 Pokémon, mientras que Hielo es el menos frecuente, con 48. Se tienen en cuenta tanto el tipo principal como el secundario.

- **Dragón tiene la mayor media de estadísticas base totales**, con 467,55 puntos después de excluir los Pokémon legendarios y míticos.

- **La novena generación tiene la mayor media de estadísticas base totales**, con 457,39 puntos, frente a los 407,64 de la primera generación.

## 3. Datos y metodología

La información procede de [PokéAPI](https://pokeapi.co/).

Fecha de descarga: 23 de diciembre de 2026.

Se utilizaron dos recursos de la API:

- `pokemon`: estadísticas, tipos, altura, peso e imágenes.
- `pokemon-species`: generación, clasificación, descripción y otros datos de la especie.

Se realizaron 2.050 peticiones para obtener información de los 1.025 Pokémon.

Los archivos JSON originales se guardaron antes de realizar la limpieza.

### Limpieza de datos

El dataset final contiene 1.025 registros y 25 columnas, sin duplicados.

Durante la limpieza se realizaron las siguientes tareas:

- Selección de las variables necesarias.
- Traducción de los nombres de los tipos al español.
- Conversión de la altura de decímetros a metros.
- Conversión del peso de hectogramos a kilogramos.
- Revisión de los tipos de datos y valores nulos.
- Cálculo del total de las seis estadísticas base.
- Exportación de los datos a CSV.
- Creación de una base de datos SQLite.

Se conservaron los valores nulos cuando representaban información no disponible o no aplicable.

### Archivos de datos

- [Dataset limpio en CSV](data/pokemon.csv)
- [Base de datos SQLite](data/pokemon.db)

## 4. Instalación y ejecución

### Requisitos

- Python 3.
- Git.
- VS Code o Jupyter Notebook para ejecutar los cuadernos.
- Power BI Desktop para abrir el panel.

El proyecto se ha desarrollado utilizando Python 3.14.

### Descargar el repositorio

```bash
git clone https://github.com/benialcala1998-dot/pokedex-de-datos.git
cd pokedex-de-datos
```

### Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### Ejecutar Streamlit

```bash
python -m streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en http://localhost:8501.

No es necesario descargar de nuevo los datos para utilizar la aplicación, ya que el repositorio incluye la base de datos SQLite.

### Reproducir el proyecto

Los notebooks deben ejecutarse en el siguiente orden:

| Fase | Notebook | Descripción |
| --- | --- | --- |
| A | [01_descarga.ipynb](notebooks/01_descarga.ipynb) | Descarga de los datos de PokéAPI. |
| B | [02_limpieza.ipynb](notebooks/02_limpieza.ipynb) | Limpieza y preparación del dataset. |
| C | [03_base_de_datos.ipynb](notebooks/03_base_de_datos.ipynb) | Creación de SQLite y consultas SQL. |
| D | [04_analisis.ipynb](notebooks/04_analisis.ipynb) | Resolución de las diez preguntas de análisis. |

Para ejecutar los notebooks puede ser necesario instalar el kernel de Python:

```bash
python -m pip install ipykernel
```

La fase de descarga necesita conexión a Internet. Los archivos JSON originales no están incluidos en GitHub.

Para consultar el panel, abrir `panel.pbix` con Power BI Desktop. Si se quieren actualizar los datos desde otro ordenador, puede ser necesario configurar la ruta del CSV.

### Estructura del proyecto

```text
pokedex-de-datos/
├── .streamlit/
│   └── config.toml
├── data/
│   ├── pokemon.csv
│   └── pokemon.db
├── docs/
│   ├── enunciado.pdf
│   └── img/
│       ├── pokedex.png
│       ├── ficha.png
│       ├── analisis.png
│       └── panel.png
├── notebooks/
│   ├── 01_descarga.ipynb
│   ├── 02_limpieza.ipynb
│   ├── 03_base_de_datos.ipynb
│   └── 04_analisis.ipynb
├── .gitignore
├── app.py
├── estilos.css
├── panel.pbix
├── requirements.txt
└── README.md
```

## 5. Reflexiones personales

### F1. Decisión tomada

He decidido conservar los valores nulos porque no siempre representan un error. Por ejemplo, un Pokémon puede no tener un segundo tipo o una evolución anterior. Eliminar estos registros supondría perder información válida.

### F2. Una conclusión explicada de forma sencilla

Los Pokémon de tipo Dragón tienen, de media, las mejores estadísticas base. Incluso quitando los legendarios y míticos, siguen ocupando el primer puesto. Esto no significa que siempre ganen un combate.

### F3. Limitaciones del análisis

El total de estadísticas base no tiene en cuenta los movimientos, las habilidades ni las ventajas entre tipos. Con más tiempo, me gustaría analizar estos factores para estudiar mejor el rendimiento en combate.

### F4. Uso de inteligencia artificial

He utilizado ChatGPT como apoyo durante el desarrollo del código, para resolver errores, entender conceptos y mejorar el diseño de Streamlit y Power BI.

He comprobado los resultados ejecutando el código, revisando los datos, realizando consultas SQL y comparando las cifras obtenidas en Python con las de Power BI. También he probado los filtros y las funcionalidades de la aplicación.

## Autor

**Benito Peña Alcalá**

Bootcamp de Análisis de Datos e Inteligencia Artificial - Upgrade Hub.

[Perfil de GitHub](https://github.com/benialcala1998-dot)

[Enunciado de la prueba técnica](docs/enunciado.pdf)

Proyecto educativo no oficial. Los datos e imágenes proceden de PokéAPI. Pokémon pertenece a sus respectivos titulares.
