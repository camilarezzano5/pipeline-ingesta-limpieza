
from src.extraccion import extraer_datos
from src.transformacion import transformar_datos
from src.carga import cargar_parquet


def main():
    print("Iniciando pipeline ETL...")

    # Archivo de entrada
    ruta_entrada = "datos/ventas.csv"

    # 1. Extracción
    datos = extraer_datos(ruta_entrada)
    print(f"Datos extraídos: {len(datos)} registros")

    # 2. Transformación
    datos_limpios = transformar_datos(datos)
    print(f"Datos después de la limpieza: {len(datos_limpios)} registros")

    # 3. Carga
    ruta_salida = "output/ventas_limpias.parquet"
    cargar_parquet(datos_limpios, ruta_salida)

    print("Pipeline ETL finalizado correctamente.")


if __name__ == "__main__":
    main()

