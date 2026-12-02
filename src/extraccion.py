
import pandas as pd
from pathlib import Path


def extraer_datos(ruta):
    """
    Lee archivos CSV o Excel y devuelve un DataFrame.
    Optimiza los tipos de datos para reducir memoria.
    """

    try:
        extension = Path(ruta).suffix.lower()

        if extension == ".csv":
            datos = pd.read_csv(ruta, low_memory=False)

        elif extension in [".xlsx", ".xls"]:
            datos = pd.read_excel(ruta)

        else:
            raise ValueError(
                f"Formato no compatible: {extension}"
            )

        # Optimización de tipos de datos
        datos = datos.convert_dtypes()

        print("Extracción realizada correctamente.")
        print(f"Cantidad de registros: {len(datos)}")
        print(f"Cantidad de columnas: {len(datos.columns)}")

        return datos

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ruta}")
        raise

    except Exception as error:
        print(f"Error durante la extracción: {error}")
        raise
