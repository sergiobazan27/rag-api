from fastapi import FastAPI, HTTPException
from lector import Pagina, leer_paginas

app = FastAPI()

paginas = leer_paginas("documentos/oso_andino.pdf")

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