import requests
import json
import time
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "mosquitto"
PORT = 1883
TOPIC = "sensori/carmiano/meteo"

while True:

    try:

        client = mqtt.Client()
        client.connect(BROKER, PORT, 60)

        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=40.35"
            "&longitude=18.05"
            "&current=temperature_2m,relative_humidity_2m"
        )

        response = requests.get(url, timeout=10)
        data = response.json()

        payload = {
            "temperatura": data["current"]["temperature_2m"],
            "umidita": data["current"]["relative_humidity_2m"],
            "timestamp": datetime.utcnow().isoformat()
        }

        client.publish(TOPIC, json.dumps(payload))

        print("Dati inviati:", payload)

    except Exception as e:
        print("Errore:", e)

    time.sleep(30)