from models.acta import Acta

def crear_actas(datos):
    actas = []

    for d in datos:
        acta = Acta(
            d["municipio"],
            d["seccion"],
            d["total"],
            d["votos"]
        )
        actas.append(acta)

    return actas