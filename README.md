# Pipeline de Ingesta y Limpieza de Datos

## 1. Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python y Pandas para automatizar la extracción, transformación y carga de datos.

El objetivo es desarrollar un proceso modular de ingesta y limpieza de datos, optimizando su estructura y almacenamiento mediante la generación de archivos en formato Parquet.

## 2. Tecnologías utilizadas

- Python
- Pandas
- PyArrow
- OpenPyXL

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
│   ├── ventas.csv
│   └── ventas.xlsx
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
    └── 04_parquet.png
```

## 4. Arquitectura del pipeline ETL

El proyecto está organizado en tres módulos independientes:

### 4.1. Extracción (extraccion.py)

Se utiliza Pandas para leer archivos de origen en formato CSV y Excel.

La función `extraer_datos()`:
- Identifica el formato del archivo.
- Lee los datos y los almacena en un DataFrame.
- Optimiza los tipos de datos mediante `convert_dtypes()`.
- Informa la cantidad de registros y columnas extraídas.

### 4.2. Transformación (transformacion.py)

La función `transformar_datos()` realiza las siguientes operaciones:

- Normalización de nombres de columnas.
- Eliminación de filas completamente vacías.
- Eliminación de registros duplicados.
- Tratamiento de valores nulos numéricos mediante la mediana.
- Tratamiento de valores nulos de
