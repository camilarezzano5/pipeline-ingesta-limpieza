# Pipeline de Ingesta y Limpieza de Datos

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un pipeline ETL (Extract, Transform, Load) modular utilizando Python y Pandas.

El objetivo es automatizar la extracción, limpieza, transformación y almacenamiento de datos provenientes de archivos CSV y Excel, generando como resultado un archivo optimizado en formato Parquet.

El proyecto busca aplicar buenas prácticas de programación, modularización, optimización de tipos de datos y organización de archivos.

## Tecnologías utilizadas

- Python
- Pandas
- PyArrow
- OpenPyXL
- xlrd
- Parquet
- Google Colab
- GitHub

## Estructura del proyecto

```text
pipeline-ingesta-limpieza/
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
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Descripción de los módulos

El pipeline está dividido en módulos independientes para facilitar su mantenimiento, reutilización y escalabilidad.

### 1. Extracción – `extraccion.py`

Este módulo se encarga de leer archivos CSV y Excel mediante Pandas.

Sus principales funcionalidades son:

- Lectura de archivos CSV y Excel.
- Validación del formato de entrada.
- Conversión de tipos de datos mediante `convert_dtypes()`.
- Optimización de columnas numéricas mediante `pd.to_numeric()` y `downcast="integer"`.
- Medición del consumo de memoria antes y después de la optimización.
- Manejo de errores durante la lectura de archivos.

### 2. Transformación – `transformacion.py`

Este módulo realiza la limpieza y normalización de los datos.

Sus principales funcionalidades son:

- Normalización de nombres de columnas.
- Eliminación de registros completamente vacíos.
- Eliminación de registros duplicados.
- Tratamiento de valores nulos.
- Reemplazo de valores faltantes en columnas numéricas mediante la mediana.
- Reemplazo de valores faltantes en columnas de texto mediante la etiqueta `sin_dato`.

### 3. Carga – `carga.py`

Este módulo se encarga de almacenar los datos procesados.

Sus funcionalidades incluyen:

- Creación automática de la carpeta de salida.
- Exportación de los datos en formato Parquet.
- Uso de PyArrow como motor de escritura.
- Visualización de la ruta y el tamaño del archivo generado.

### 4. Ejecución principal – `main.py`

Este archivo coordina las tres etapas del pipeline ETL:

1. Extracción de datos.
2. Transformación y limpieza.
3. Carga y almacenamiento en formato Parquet.

## Optimización de tipos de datos y memoria

Durante la etapa de extracción se implementó una optimización de los tipos de datos mediante `convert_dtypes()` y `pd.to_numeric()` con la opción `downcast="integer"`.

También se incorporó una medición del consumo de memoria antes y después de la optimización.

En la ejecución de prueba se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Memoria inicial | 1.147 bytes |
| Memoria final | 1.059 bytes |
| Variación de memoria | 7,67 % de reducción |

Esta optimización permite utilizar los recursos de memoria de manera más eficiente durante el procesamiento de los datos.

## Instalación

Para instalar las dependencias necesarias, ejecutar:

```bash
pip install -r requirements.txt
```

## Ejecución del pipeline

Desde la carpeta principal del proyecto, ejecutar:

```bash
python main.py
```

El pipeline realizará automáticamente las etapas de extracción, transformación y carga.

## Resultados de la ejecución

En la prueba realizada se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Registros extraídos | 8 |
| Columnas procesadas | 5 |
| Registros finales | 7 |
| Valores nulos restantes | 0 |
| Archivo generado | ventas_limpias.parquet |
| Tamaño del archivo | 3.612 bytes |

El proceso finalizó correctamente y generó el archivo Parquet en la carpeta `output/`.

## Justificación del formato Parquet

Se eligió el formato Parquet para almacenar los datos transformados debido a que es un formato columnar que permite una lectura eficiente de la información.

Entre sus principales ventajas se destacan:

- Compresión y almacenamiento eficiente.
- Lectura selectiva de columnas.
- Conservación de los tipos de datos.
- Buen rendimiento en procesos de análisis de datos.
- Compatibilidad con herramientas utilizadas en proyectos de Machine Learning y procesamiento de datos.

Por estas características, Parquet resulta adecuado para almacenar los datos limpios y facilitar su utilización en etapas posteriores de análisis y modelado.

## Evidencias del proyecto

Dentro de la carpeta `evidencias/` se incluyen capturas de pantalla que documentan las distintas etapas del desarrollo:

- `01_extraccion.png`: proceso de extracción de datos.
- `02_transformacion.png`: proceso de limpieza y transformación.
- `03_ejecucion.png`: ejecución completa del pipeline ETL.
- `04_parquet.png`: archivo Parquet generado.

## Conclusión

El desarrollo de este proyecto permitió implementar un pipeline ETL modular utilizando Python y Pandas, aplicando técnicas de extracción, limpieza, normalización y almacenamiento de datos.

Además, se incorporaron mecanismos de optimización de tipos de datos y medición del consumo de memoria, mejorando la eficiencia del procesamiento.

La modularización facilita el mantenimiento y la reutilización del código, mientras que el almacenamiento en formato Parquet permite disponer de datos estructurados y preparados para futuras etapas de análisis y Machine Learning.

## Autor

Proyecto desarrollado como práctica de adquisición, transformación y almacenamiento de datos.
