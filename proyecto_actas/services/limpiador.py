import pandas as pd

def limpiar_datos(df):
    datos = []

    municipio = str(df.iloc[0, 1]).replace("MUNICIPIO : ", "").strip()

    # Nombres reales de cada fila
    filas_partidos = {
        3: "PAN_PRI_PRD_VERDE",
        4: "VERDE",
        5: "PT",
        6: "MOVIMIENTO_CIUDADANO",
        7: "MORENA",
        8: "VERDE_PT_MORENA",
        9: "VERDE_PT",
        10: "VERDE_MORENA",
        11: "PT_MORENA",
        12: "NO_REGISTRADOS",
        13: "NULOS"
    }

    # Las columnas 4 a 21 contienen las secciones reales
    for col in range(4, 22):
        try:
            seccion = int(df.iloc[2, col])
            total = int(df.iloc[14, col])
        except:
            continue

        votos = {}

        for fila, nombre_partido in filas_partidos.items():
            valor = df.iloc[fila, col]

            if pd.isna(valor):
                valor = 0

            votos[nombre_partido] = int(valor)

        datos.append({
            "municipio": municipio,
            "seccion": seccion,
            "total": total,
            "votos": votos
        })

    return datos