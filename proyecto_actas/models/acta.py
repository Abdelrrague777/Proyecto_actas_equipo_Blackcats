class Acta:
    def __init__(self, municipio, seccion, total, votos):
        self.municipio = municipio
        self.seccion = str(seccion)
        self.total = int(total)
        self.votos = votos

    def suma_votos(self):
        return sum(self.votos.values())

    def validar(self):
        return self.total == self.suma_votos()

    def mostrar(self):
        ancho = 55
        print("\n" + "=" * ancho)
        print(f"🗳️  ACTA - SECCIÓN {self.seccion}".center(ancho))
        print("=" * ancho)
        print(f"Municipio : {self.municipio}")
        print(f"Total Acta: {self.total}")
        print(f"Suma Votos: {self.suma_votos()}")
        print(f"Estado    : {'✅ CORRECTA' if self.validar() else '❌ ERROR'}")
        print("-" * ancho)
        print("Detalle de votos:")
        print("-" * ancho)

        for partido, votos in self.votos.items():
            print(f"{partido:<30} {votos:>8}")

        print("=" * ancho)