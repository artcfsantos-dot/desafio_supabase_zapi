import requests
import os
from dotenv import load_dotenv

load_dotenv()

INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
TOKEN = os.getenv("ZAPI_TOKEN")

def enviar_mensagem(telefone, nome):
    url = f"https://api.z-api.io/instances/3F4C8D785C5CB2009C468645B9B7D1FC/token/BE5032F20F3157CD807537CE/send-text"

    payload = {
        "phone": telefone,
        "message": f"Olá, {nome} tudo bem com você?"
    }

    resposta = requests.post(url, json=payload)

    print(
        f"Mensagem enviada para {nome}:",
        resposta.status_code
    )