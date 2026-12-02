# Pipeline de Ingesta y Limpieza de Datos

## 1. Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python y Pandas para automatizar el proceso de extracción, transformación y carga de datos.

El objetivo es desarrollar un proceso modular que permita importar datos desde archivos CSV, realizar tareas de limpieza y normalización, gestionar valores nulos y duplicados, y almacenar los resultados en formato Parquet.

El proyecto busca aplicar buenas prácticas de programación, organización modular y optimización del almacenamiento de datos.

## 2. Tecnologías utilizadas

- **Python:** lenguaje utilizado para desarrollar el pipeline.
- **Pandas:** biblioteca para la manipulación y transformación de datos.
- **PyArrow:** motor utilizado para exportar los datos en formato Parquet.
- **OpenPyXL:** biblioteca para trabajar con archivos Excel.

## 3. Estructura del proyecto

El proyecto presenta la siguiente organización:

```text
pipeline-ingesta-limpieza/
│
├── datos/
│   └── ventas.csv
│
├── evidencias/
│   ├── 01_extraccion.png
│   ├── 02_transformacion.png
│   ├── 03_ejecucion.png
│   ├── 04_parquet.png
│   └── README.md
│
├── output/
│   └── ventas_limpias.parquet
│
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   ├── transformacion
