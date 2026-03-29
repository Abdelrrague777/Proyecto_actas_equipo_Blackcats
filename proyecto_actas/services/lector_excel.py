import pandas as pd
import os

def leer_excel(ruta):
    if not os.path.exists(ruta):
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    extension = os.path.splitext(ruta)[1].lower()

    if extension == ".csv":
        try:
            df = pd.read_csv(ruta, header=None, encoding="utf-8")
        except UnicodeDecodeError:
            df = pd.read_csv(ruta, header=None, encoding="latin1")
    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(ruta, header=None)
    else:
        raise ValueError("Formato no soportado. Usa .csv, .xlsx o .xls")

    return df