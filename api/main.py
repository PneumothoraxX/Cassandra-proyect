from fastapi import FastAPI
from cassandra.cluster import Cluster
import time
import socket  # <--- IMPORTANTE: Nueva importación

session = None
CASSANDRA_NODES = ['cassandra-1', 'cassandra-2']

app = FastAPI()

def ger_cassandra_session():
    cluster = None
    while True:
        try:
            print("[INFO] Conectado a Cassandra...")
            print("-" * 50)
            cluster = Cluster(contact_points=CASSANDRA_NODES)
            session = cluster.connect("iot")
            return session
        except Exception as e:
            print("[INFO] Error conectando a Cassandra, reintentando...", e)
            time.sleep(3)


@app.on_event("startup")
def connect_to_cassandra():
    global session
    session = ger_cassandra_session()

@app.get("/")
def read_root():
    return {"message": "API IoT activa"}

@app.post("/api/sensor-data")
async def receive_data(data: dict):

    query = """
    INSERT INTO mediciones (device_id, date, time, temperature, humidity)
    VALUES (%s, %s, %s, %s, %s)
    """
    try:
        result = session.execute(query, (
            data["device_id"],
            data["date"],
            data["time"],
            data["temperature"],
            data["humidity"]
        ))

        # --- CORRECCIÓN ---
        # Obtenemos el OBJETO Host (no es un string)
        coordinator_host_object = result.response_future.coordinator_host
        
        # Extraemos la IP directamente del atributo .address
        coordinator_ip = coordinator_host_object.address 
        
        try:
            # Resolvemos el nombre (DNS Inverso)
            node_name = socket.gethostbyaddr(coordinator_ip)[0]
        except Exception:
            node_name = coordinator_ip # Si falla, usamos la IP
        # ------------------

        print(f"[INFO] DATOS ENVIADOS A CASSANDRA:")
        print(f"[DATA] {data}")
        print(f"[COORDINATOR NODE] {node_name}")
        print("-" * 50)

        return {"status": "success", "saved": data}
    except Exception as e:
        print("[ERROR] Error al guardar datos en Cassandra:", e)
        return {"status": "error", "message": str(e)}