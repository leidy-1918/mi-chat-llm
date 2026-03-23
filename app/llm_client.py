import requests
import time

def consultar_modelo(prompt, modelo="gemma2:2b"):
    url = "http://localhost:11434/api/generate"

    data = {
        "model": modelo,
        "prompt": prompt,
        "stream": False
    }

    inicio = time.time()

    response = requests.post(url, json=data)

    tiempo = round(time.time() - inicio, 2)

    respuesta = response.json()["response"]

    return respuesta, tiempo