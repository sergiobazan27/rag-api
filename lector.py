from pypdf import PdfReader
from dataclasses import dataclass

TITULO = "Plan Nacional de Conservación del Oso Andino"

@dataclass(frozen=True)
class Pagina:
    numero: int
    text: str

def limpiar(text: str) -> str:
    lineas_limpias = []
    for linea in text.splitlines():
        linea = linea.strip()
        if linea == "" or linea.isdigit() or linea.startswith(TITULO):
            continue
        lineas_limpias.append(linea)
    return "\n".join(lineas_limpias)


def leer_paginas(ruta: str) -> list[Pagina]:
    lector = PdfReader(ruta)
    result = []

    for numero, pagina in enumerate(lector.pages, 1):
        pagina_limpia = limpiar(pagina.extract_text())
        if len(pagina_limpia) > 0:
            result.append(Pagina(numero, pagina_limpia))

    return result

if __name__ == "__main__":
    paginas = leer_paginas("documentos/oso_andino.pdf")
    print(len(paginas))
    print(paginas[0].numero)