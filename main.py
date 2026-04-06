import requests

def obter_rgb(texto):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Converta a cor descrita na frase em um valor RGB.
    Responda apenas no formato: R,G,B

    Frase: {texto}
    """

    response = requests.post(url, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    resultado = response.json()["response"].strip()
    return resultado


def gerar_html(rgb):
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cor Gerada</title>
    </head>
    <body>
        <h1>Cor: RGB({rgb})</h1>
        <div style="
            width: 200px;
            height: 200px;
            background-color: rgb({rgb});
            border: 1px solid black;
        "></div>
    </body>
    </html>
    """

    with open("cor.html", "w", encoding="utf-8") as f:
        f.write(html)


texto = input("Digite uma frase com cor: ")

rgb = obter_rgb(texto)
print("RGB:", rgb)

gerar_html(rgb)

print("Arquivo 'cor.html' gerado com sucesso!")
