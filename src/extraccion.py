
import pandas as pd
from pathlib import Path


def extraer_datos(ruta):
    """
    Lee archivos CSV o Excel y devuelve un DataFrame.
    Optimiza los tipos de datos numéricos y muestra
    el consumo de memoria antes y después del proceso.
    """

    try:
        extension = Path(ruta).suffix.lower()

        # 1. Extracción de datos
        if extension == ".csv":
            datos = pd.read_csv(ruta, low_memory=False)

        elif extension in [".xlsx", ".xls"]:
            datos = pd.read_excel(ruta)

        else:
            raise ValueError(
                f"Formato no compatible: {extension}"
            )

        # 2. Medir memoria inicial
        memoria_inicial = datos.memory_usage(deep=True).sum()

        # 3. Convertir tipos de datos
        datos = datos.convert_dtypes()

        # 4. Optimizar columnas numéricas enteras
        columnas_numericas = datos.select_dtypes(
            include=["integer"]
        ).columns

        for columna in columnas_numericas:
            datos[columna] = pd.to_numeric(
                datos[columna],
                downcast="integer"
            )

        # 5. Medir memoria final
        memoria_final = datos.memory_usage(deep=True).sum()

        print("Extracción realizada correctamente.")
        print(f"Cantidad de registros: {len(datos)}")
        print(f"Cantidad de columnas: {len(datos.columns)}")
        print(f"Memoria inicial: {memoria_inicial} bytes")
        print(f"Memoria final: {memoria_final} bytes")

        if memoria_inicial > 0:
            reduccion = (
                (memoria_inicial - memoria_final)
                / memoria_inicial
            ) * 100

            print(f"Variación de memoria: {reduccion:.2f}%")

        return datos

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ruta}")
        raise

    except Exception as error:
        print(f"Error durante la extracción: {error}")
        raise
