import pandas as pd

# Leer archivo Excel
df = pd.read_excel("data/BOLETAS VALLE DE BRAVO.xlsx", header=None)

# Mostrar las primeras filas
print("\n===== CONTENIDO DEL EXCEL =====")
print(df.head())

# Mostrar una fila completa
print("\n===== PRIMERA FILA =====")
print(df.iloc[0])