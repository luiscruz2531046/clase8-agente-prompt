import json


def validar_json(texto):

    try:
        data = json.loads(texto)

        campos = [
            "resumen",
            "parametros",
            "retorno",
            "advertencias"
        ]

        return all(campo in data for campo in campos)

    except:
        return False


def guardar_salida(nombre, contenido):

    with open(nombre, "w", encoding="utf-8") as f:
        f.write(contenido)