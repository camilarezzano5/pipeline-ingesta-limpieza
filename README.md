# Pipeline de Ingesta y Limpieza de Datos

## 1. Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python y Pandas para automatizar la extracción, transformación y carga de datos.

El objetivo es desarrollar un proceso modular de ingesta y limpieza de datos, optimizando su estructura y almacenamiento mediante la generación de archivos en formato Parquet.

El proyecto permite aplicar técnicas de limpieza, normalización y tratamiento de valores nulos, facilitando la preparación de los datos para futuros procesos de análisis.

## 2. Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar el pipeline.
- **Pandas:** biblioteca para la manipulación y transformación de datos.
- **PyArrow:** motor utilizado para exportar los datos en formato Parquet.
- **OpenPyXL:** biblioteca disponible para trabajar con archivos Excel.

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

La carpeta `datos/` contiene el archivo original. La carpeta `src/` almacena los módulos del proceso ETL. La carpeta `output/` contiene el archivo generado y `evidencias/` reúne las capturas de pantalla que documentan la ejecución.

## 4. Arquitectura del pipeline ETL

El proyecto está organizado en tres módulos independientes que permiten separar las responsabilidades de cada etapa del proceso.

### 4.1. Extracción (extraccion.py)

La función `extraer_datos()` se encarga de:

- Leer archivos CSV mediante `pd.read_csv()`.
- Leer archivos Excel en formatos `.xlsx` y `.xls` mediante `pd.read_excel()`.
- Cargar los datos en un DataFrame de Pandas.
- Optimizar los tipos de datos mediante `convert_dtypes()`.
- Validar los formatos de archivo admitidos.
- Informar la cantidad de registros y columnas extraídas.
- Gestionar posibles errores durante la lectura del archivo.

El archivo utilizado actualmente como entrada es `datos/ventas.csv`, aunque el módulo también admite archivos Excel.

### 4.2. Transformación (transformacion.py)

La función `transformar_datos()` realiza las siguientes operaciones:

- Normalización de los nombres de las columnas.
- Eliminación de filas completamente vacías.
- Eliminación de registros duplicados.
- Tratamiento de valores nulos numéricos mediante la mediana.
- Tratamiento de valores nulos de texto mediante la categoría `sin_dato`.
- Verificación de los valores nulos restantes.

Estas operaciones permiten mejorar la calidad y consistencia de los datos.

### 4.3. Carga (carga.py)

La función `cargar_parquet()` se encarga de:

- Crear automáticamente la carpeta de salida si no existe.
- Exportar los datos transformados en formato Parquet.
- Utilizar PyArrow como motor de escritura.
- Excluir el índice del DataFrame durante la exportación.
- Informar la ubicación y el tamaño del archivo generado.
- Gestionar posibles errores durante la carga.

El archivo resultante se almacena en:

`output/ventas_limpias.parquet`

## 5. Instalación y configuración

Para ejecutar el proyecto localmente, seguir los siguientes pasos:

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

El archivo `main.py` funciona como punto de entrada y coordina las tres etapas del pipeline ETL:

1. Extracción de los datos originales.
2. Transformación y limpieza de los registros.
3. Carga y exportación de los datos en formato Parquet.

La carpeta `output/` se crea automáticamente si no existe.

El proyecto también fue ejecutado y verificado utilizando Google Colab.

## 7. Resultados obtenidos

Durante la ejecución del pipeline se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Registros originales | 8 |
| Columnas originales | 5 |
| Registros finales | 7 |
| Columnas finales | 5 |
| Valores nulos restantes | 0 |

Se verificó la correcta ejecución de las etapas de extracción, transformación y carga.

Además, se comprobó la generación del archivo `ventas_limpias.parquet` y su correcta lectura mediante Pandas.

## 8. Evidencias del proyecto

En la carpeta `evidencias/` se incluyen capturas de pantalla que permiten verificar las distintas etapas del proceso:

- **01_extraccion.png:** visualización de los datos originales y resultado de la extracción.
- **02_transformacion.png:** aplicación de los procesos de limpieza y tratamiento de valores nulos.
- **03_ejecucion.png:** ejecución completa del pipeline ETL y resultados obtenidos.
- **04_parquet.png:** comprobación de la generación y lectura del archivo Parquet.

Estas evidencias documentan el funcionamiento del proyecto y los resultados obtenidos.

## 9. Conclusión

El desarrollo de este proyecto permitió implementar un pipeline ETL modular utilizando Python y Pandas, aplicando técnicas de extracción, limpieza, transformación y almacenamiento de datos.

La organización del código en módulos independientes facilita su mantenimiento, reutilización y ampliación.

Finalmente, la exportación en formato Parquet permite disponer de un conjunto de datos procesado y estructurado, preparado para su utilización en futuros proyectos de análisis de datos.

## 10. Autora

**Camila Rezzano**

Proyecto desarrollado como práctica de ingesta, transformación y almacenamiento de datos.
