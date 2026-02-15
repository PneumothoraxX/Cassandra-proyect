import requests
import time
import random
from datetime import datetime

class SensorIOT:
    def __init__(self, device_id, intervalo_envio=5):
        self.device_id = device_id
        self.intervalo_envio = intervalo_envio
        self.flag_control = False
        # ESTO NO DEBERIA ESTAR HARDCODEADO, YA QUE EN PUEDE CAMBIAR
        self.api_url = "http://iot-api:8000/api/sensor-data"

    def power_on(self):
        self.flag_control = True
        print(f"[INFO] Iniciando sensor {self.device_id}...")
        print("-" * 50)
        while self.flag_control:
            # Envia a la API cada cierto tiempo
            self.enviar_datos()
            time.sleep(self.intervalo_envio)        
        
    def enviar_datos(self):
        data = self.generate_data()
        try:
            response = requests.post(self.api_url, json=data)
            print(f"[INFO] DATOS ENVIADOS AL SERVIDOR :")
            print(f"[DATA] {data}") 
            print("-" * 50)
        except Exception as e:
            print("[ERROR] Error al enviar datos:", e)

    def turn_off(self,):
        self.flag_control = False  

    def generate_data(self):
        return {
            "device_id": self.device_id,
            "temperature": round(random.uniform(18, 35), 2),
            "humidity": round(random.uniform(40, 90), 2),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S")
        }
