from services.lector_excel import leer_excel
from services.limpiador import limpiar_datos
from services.creador import crear_actas


def imprimir_resumen(actas):
    total_actas = len(actas)
    correctas = sum(1 for a in actas if a.validar())
    errores = total_actas - correctas

    print("\n" + "█" * 70)
    print("📊 RESUMEN GENERAL DEL PROCESAMIENTO".center(70))
    print("█" * 70)
    print(f"{'Municipio:':<20} {actas[0].municipio if actas else 'N/A'}")
    print(f"{'Total de actas:':<20} {total_actas}")
    print(f"{'Actas correctas:':<20} {correctas} ✅")
    print(f"{'Actas con error:':<20} {errores} ❌")
    print("█" * 70)


def imprimir_errores(actas):
    errores = [a for a in actas if not a.validar()]

    if not errores:
        print("\n🎉 Todas las actas cuadran correctamente.")
        return

    print("\n" + "!" * 70)
    print("❌ ACTAS CON INCONSISTENCIAS".center(70))
    print("!" * 70)

    for acta in errores:
        diferencia = acta.total - acta.suma_votos()
        print(
            f"Sección {acta.seccion:<6} | "
            f"Total: {acta.total:<5} | "
            f"Suma: {acta.suma_votos():<5} | "
            f"Diferencia: {diferencia}"
        )


def main():
    print("\n📥 Leyendo archivo...")

    df = leer_excel("data/BOLETAS-VALLE-DE-BRAVO.csv")

    print("✅ Archivo cargado correctamente.")
    print(f"📄 Dimensiones del archivo: {df.shape[0]} filas x {df.shape[1]} columnas")

    print("\n🧹 Limpiando datos...")
    datos = limpiar_datos(df)
    print(f"✅ Se detectaron {len(datos)} actas.")

    print("\n🏗️ Creando objetos Acta...")
    actas = crear_actas(datos)
    print(f"✅ Se crearon {len(actas)} objetos Acta.")

    imprimir_resumen(actas)

    print("\n🔍 VALIDACIÓN DETALLADA")
    print("-" * 70)

    for acta in actas:
        estado = "✅" if acta.validar() else "❌"
        print(
            f"Sección {acta.seccion:<6} | "
            f"Total: {acta.total:<5} | "
            f"Suma: {acta.suma_votos():<5} | "
            f"Estado: {estado}"
        )

    imprimir_errores(actas)

    print("\n📌 Mostrando detalle completo de cada acta...")
    for acta in actas:
        acta.mostrar()


if __name__ == "__main__":
    main()