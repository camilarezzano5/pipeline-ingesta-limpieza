# Pipeline de Ingesta y Limpieza de Datos

## 1. Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python y Pandas para automatizar el proceso de extracción, transformación y carga de datos.

El objetivo es desarrollar un proceso modular de ingesta y limpieza de datos, optimizando su estructura y almacenamiento mediante la generación de archivos en formato Parquet.

El proyecto permite aplicar técnicas de limpieza, normalización y tratamiento de valores nulos, facilitando la preparación de datos para futuros procesos de análisis y Machine Learning.

## 2. Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar el pipeline.
- **Pandas:** biblioteca para la manipulación y transformación de datos.
- **PyArrow:** motor utilizado para exportar los datos en formato Parquet.
- **OpenPyXL:** biblioteca para trabajar con archivos Excel.

## 3. Estructura del proyecto

```text
pipeline-ingesta-limpieza/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── datos/
│   └── ventas.csv
│
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   ├── transformacion.py
│   └── carga.py
│
├── output/
│   └── ventas_limpias.parquet
│
└── evidencias/
    ├── 01_extraccion.png
    ├── 02_transformacion.png
    ├── 03_ejecucion.png
    ├── 04_parquet.png
    └── README.md
```

La carpeta `datos/` contiene el archivo original. La carpeta `src/` almacena los módulos del proceso ETL. La carpeta `output/` contiene el archivo generado y `e
