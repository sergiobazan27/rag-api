from dataclasses import dataclass
from lector import Pagina, leer_paginas

@dataclass(frozen=True)
class Fragmento:
    pagina: int
    texto: str

def dividir(texto: str, maximo: int) -> list[str]:
    fragmentos = []
    actual = ""
    for linea in texto.splitlines():
        if actual == "":
            actual = linea
        elif len(actual + "\n" + linea) <= maximo:
            actual = actual + "\n" + linea
        else:
            fragmentos.append(actual)
            actual = linea
    if actual != "":
        fragmentos.append(actual)
    return fragmentos

def crear_fragmentos(paginas: list[Pagina], maximo: int) -> list[Fragmento]:
    fragmentos = []

    for pagina in paginas:
        for texto_dividido in dividir(pagina.text, maximo):
            fragmentos.append(Fragmento(pagina.numero, texto_dividido))

    return fragmentos


if __name__ == "__main__":
    paginas = leer_paginas("documentos/oso_andino.pdf")
    fragmentos = crear_fragmentos(paginas, 300)
    print(len(fragmentos))
    print(fragmentos[0].pagina)
    print(fragmentos[41])