from sentence_transformers import SentenceTransformer

MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

if __name__ == "__main__":
    modelo = SentenceTransformer(MODELO)
    textos = ["El oso come frutas y plantas", "El envío a Lima tarda dos días"]
    pregunta = "¿Qué come el oso?"

    vectores = modelo.encode(textos)
    vector_pregunta = modelo.encode(pregunta)

    print(modelo.similarity(vector_pregunta, vectores))