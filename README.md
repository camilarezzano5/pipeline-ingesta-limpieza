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
│   └── ventas.csv
│
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   ├── transformacion.py
│   └── carga.py
│
├── output/
│
└── evidencias/
```

## 4. Arquitectura del pipeline ETL

El proyecto está organizado en tres módulos independientes.

### 4.1. Extracción (extraccion.py)

La función `extraer_datos()` permite:

- Leer archivos CSV y Excel.
- Cargar los datos en un DataFrame de Pandas.
- Optimizar los tipos de datos mediante `convert_dtypes()`.
- Informar la cantidad de registros y columnas extraídas.

El archivo utilizado actualmente como entrada es `datos/ventas.csv`.

### 4.2. Transformación (transformacion.py)

La función `transformar_datos()` realiza las siguientes operaciones:

- Normalización de nombres de columnas.
- Eliminación de filas completamente vacías.
- Eliminación de registros duplicados.
- Tratamiento de valores nulos numéricos mediante la mediana.
- Tratamiento de valores nulos de texto mediante la categoría "sin_dato".

### 4.3. Carga (carga.py)

La función `cargar_parquet()` permite:

- Crear automáticamente la carpeta de salida.
- Exportar los datos transformados a formato Parquet.
- Utilizar PyArrow como motor de escritura.
- Informar el tamaño del archivo generado.

## 5. Instalación y configuración

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/camilarezzano5/pipeline-ingesta-limpieza.git
```

### Paso 2. Ingresar a la carpeta del proyecto

```bash
cd pipeline-ingesta-limpieza
```

### Paso 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## 6. Ejecución del proyecto

Desde la carpeta principal del repositorio, ejecutar:

```bash
python main.py
```


