def prompt_A(codigo):

    return f'''
Documenta esta función:

{codigo}
'''


def prompt_B(codigo):

    return f'''
Eres un ingeniero senior especializado en documentación Python.

Analiza este código.

===== CODIGO =====

{codigo}

===== FIN =====

Reglas:

- máximo 120 palabras
- tono profesional
- explicar parámetros
- explicar retorno
'''


def prompt_C(codigo):

    return f"""
Eres un sistema que genera documentación técnica.

Analiza:

<<<
{codigo}
>>>

INSTRUCCIONES:

1. Responder SOLO JSON.
2. No usar markdown.
3. No explicar nada.
4. No escribir texto antes o después.

Formato exacto:

{{
  "resumen":"",
  "parametros":"",
  "retorno":"",
  "advertencias":""
}}

Si agregas texto extra, la respuesta es incorrecta.
"""