from sentence_transformers import SentenceTransformer
from fragmentos import Fragmento, crear_fragmentos
from lector import leer_paginas

MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

class Buscador:
    def __init__(self, fragmentos: list[Fragmento]):
        self.modelo = SentenceTransformer(MODELO)
        self.fragmentos = fragmentos
        self.vec_fragmentos = self.modelo.encode([fragmento.texto for fragmento in fragmentos])

    def buscar(self, pregunta: str, cantidad: int) -> list[Fragmento]:
        vec_pregunta = self.modelo.encode(pregunta)
        notas = self.modelo.similarity(vec_pregunta, self.vec_fragmentos)[0]
        frag_notas = zip(self.fragmentos, notas)
        frag_notas_ordenado = sorted(frag_notas, key=lambda frag_nota: frag_nota[1], reverse=True)
        return [fragment[0] for fragment in frag_notas_ordenado][:cantidad]

        

if __name__ == "__main__":
    paginas = leer_paginas("documentos/oso_andino.pdf")
    buscador = Buscador(crear_fragmentos(paginas, 300))
    for fragmento in buscador.buscar("¿Por qué cazan al oso?", 3):
        print(fragmento.pagina)
        print(fragmento.texto)
        print("\n")