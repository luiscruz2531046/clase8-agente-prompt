import requests

from config import URL, MODEL
from prompts import prompt_A, prompt_B, prompt_C
from utils import validar_json, guardar_salida


def consultar_llm(prompt):

    payload = {

        "model": MODEL,

        "messages": [
            {
                "role":"user",
                "content": prompt
            }
        ],

        "temperature":0.2
    }

    try:

        response = requests.post(URL, json=payload)

        if response.status_code != 200:
            raise Exception("Error API")

        texto = response.json()["choices"][0]["message"]["content"]

        return texto

    except requests.exceptions.ConnectionError:

        raise Exception("LM Studio no está activo")


def documentar(codigo, variante):

    if variante == "A":

        prompt = prompt_A(codigo)

    elif variante == "B":

        prompt = prompt_B(codigo)

    elif variante == "C":

        prompt = prompt_C(codigo)

    else:

        raise ValueError("Variante inválida")

    respuesta = consultar_llm(prompt)

    if variante == "C":

        if not validar_json(respuesta):
            raise Exception("JSON inválido")

    return respuesta


def main():

    codigo = '''
def procesar_lista(numeros):

    if not numeros:
        return None

    promedio = sum(numeros)/len(numeros)

    if promedio > 100:
        print("valor alto")

    return promedio
'''

    for variante in ["A","B","C"]:

        resultado = documentar(codigo, variante)

        print("\n====================")
        print("VARIANTE", variante)
        print("====================")
        print(resultado)

        if variante == "C":
            archivo = "outputs/variante_C.json"
        else:
            archivo = f"outputs/variante_{variante}.txt"

        guardar_salida(archivo, resultado)


if __name__ == "__main__":
    main()