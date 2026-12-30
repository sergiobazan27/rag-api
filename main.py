from fastapi import FastAPI, HTTPException
from lector import Pagina, leer_paginas
from pydantic import BaseModel, Field
from buscador import Buscador
from fragmentos import crear_fragmentos, Fragmento
from asistente import responder

app = FastAPI()

class Consulta(BaseModel):
    pregunta: str = Field(min_length=1)
    cantidad: int = Field(default=3, ge=1, le=3)

class Respuesta(BaseModel):
    texto: str | None
    paginas: list[int]


paginas = leer_paginas("documentos/oso_andino.pdf")
buscador = Buscador(crear_fragmentos(paginas, 300))

@app.get("/")
def hola_mundo() -> dict[str, str]:
    return { "mensaje": "Hola mundo " }

@app.get("/health")
def health() -> dict[str, str]:
    return {"estado": "ok"}

@app.get("/paginas/{numero}")
def obtener_pagina(numero: int) -> Pagina:
    for pagina in paginas:
        if pagina.numero == numero:
            return pagina
    raise HTTPException(status_code=404, detail="Página no encontrada")

@app.post("/buscar")
def buscar(consulta: Consulta) -> list[Fragmento]:
    return buscador.buscar(consulta.pregunta, consulta.cantidad)

@app.post("/preguntas")
def preguntas(consulta: Consulta) -> Respuesta:
    fragmentos = buscador.buscar(consulta.pregunta, consulta.cantidad)
    try:
        respuesta = responder(consulta.pregunta, fragmentos)
    except ConnectionError:
        raise HTTPException(status_code=503, detail="El modelo no está disponible")
    numeros = [fragment.pagina for fragment in fragmentos]
    return Respuesta(texto=respuesta, paginas=numeros)