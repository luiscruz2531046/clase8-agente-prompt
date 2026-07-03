import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from utils import validar_json


def test_json_valido():

    ejemplo = '''
{
 "resumen":"funcion",
 "parametros":"lista",
 "retorno":"promedio",
 "advertencias":"ninguna"
}
'''

    assert validar_json(ejemplo) is True


def test_json_invalido():

    ejemplo = "hola"

    assert validar_json(ejemplo) is False