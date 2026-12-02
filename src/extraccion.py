
import pandas as pd
from pathlib import Path

def extraer_datos(ruta):
    try:
        extension = Path(ruta).suffix.lower()

        if extension == ".csv":
            datos = pd.read_csv(ruta, low_memory=False)
        elif extension in [".xlsx", ".xls"]:
            datos = pd.read_excel(ruta)
        else:
            raise ValueError(f"Formato no compatible: {extension}")

        memoria_inicial = datos.memory_usage(deep=True).sum()
        datos = datos.convert_dtypes()

        columnas_numericas = datos.select_dtypes(include=["integer"]).columns

        for columna in columnas_numericas:
            datos[columna] = pd.to_numeric(
                datos[columna], downcast="integer"
            )

        memoria_final = datos.memory_usage(deep=True).sum()

        print("Extracción realizada correctamente.")
        print(f"Cantidad de registros: {len(datos)}")
        print(f"Cantidad de columnas: {len(datos.columns)}")
        print(f"Memoria inicial: {memoria_inicial} bytes")
        print(f"Memoria final: {memoria_final} bytes")

        if memoria_inicial > 0:
            variacion = (
                (memoria_inicial - memoria_final) / memoria_inicial
            ) * 100
            print(f"Variación de memoria: {variacion:.2f}%")

        return datos

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ruta}")
        raise

    except Exception as error:
        print(f"Error durante la extracción: {error}")
        raise
