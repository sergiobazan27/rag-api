from fragmentos import Fragmento
import ollama

MODELO_LLM = "qwen3.5:2b"

INSTRUCCIONES = "Responde solo con el contexto. Si no está la respuesta, di: No lo sé."

def armar_prompt(pregunta: str, fragmentos: list[Fragmento]) -> str:
    contexto = ""

    lineas = []
    for fragmento in fragmentos:
        lineas.append(f"[Página {fragmento.pagina}] {fragmento.texto}")

    contexto = "\n".join(lineas)

    return f"{INSTRUCCIONES}\nContexto:\n{contexto}\nPregunta: {pregunta}"


def responder(pregunta: str, fragmentos: list[Fragmento]) -> str | None:
    prompt = armar_prompt(pregunta, fragmentos)
    respuesta = ollama.chat(
        model=MODELO_LLM,
        messages=[{"role": "user", "content": prompt}],
        think=False,
        options={"temperature": 0}
    )
    return respuesta.message.content



if __name__ == "__main__":
    fragmentos = [
        Fragmento(10, "En el Perú, la población se estima en 5750 individuos."),
        Fragmento(7, "El 90% de su dieta es vegetal."),
    ]
    print(responder("¿Cuántos osos hay?", fragmentos))
    print(responder("¿Cuál es la capital de Francia?", fragmentos))