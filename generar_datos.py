import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# ---------- FUNCIÓN PARA GENERAR LOGS SIMULADOS ----------
def generar_logs(n=5000):
    data = []
    for _ in range(n):
        usuario = fake.user_name()
        ip = fake.ipv4()
        evento = random.choice(["LOGIN_OK", "LOGIN_FAIL", "ACCESS_FILE", "EXEC_COMMAND"])
        fecha = fake.date_time_between(start_date="-7d", end_date="now")
        data.append([fecha, usuario, ip, evento])
    
    df_logs = pd.DataFrame(data, columns=["timestamp", "usuario", "ip", "evento"])
    return df_logs

# ---------- FUNCIÓN PARA GENERAR SECUENCIAS DE COMPORTAMIENTO ----------
def generar_secuencias(n_usuarios=200, n_eventos=50):
    data = []
    for i in range(n_usuarios):
        usuario = fake.user_name()
        timestamp = datetime.now()
        for _ in range(n_eventos):
            accion = random.choice(["ABRIR_APP", "DESCARGAR_ARCHIVO", "ENVIAR_EMAIL", "ACCEDER_DB"])
            timestamp += timedelta(minutes=random.randint(1, 30))
            data.append([usuario, timestamp, accion])
    
    df_seq = pd.DataFrame(data, columns=["usuario", "timestamp", "accion"])
    return df_seq

# ---------- FUNCIÓN PARA GENERAR PATRONES DE RED ----------
def generar_patrones_red(n=8000):
    data = []
    for _ in range(n):
        timestamp = fake.date_time_between(start_date="-7d", end_date="now")
        ip_origen = fake.ipv4()
        ip_destino = fake.ipv4()
        protocolo = random.choice(["TCP", "UDP", "ICMP"])
        tamano_paquete = random.randint(20, 1500)  # Bytes
        duracion = round(random.uniform(0.01, 5.0), 2)  # Segundos
        bytes_totales = tamano_paquete * random.randint(1, 10)
        etiqueta = random.choice(["Normal", "Anomalo"])  # Simulamos tráfico anómalo
        
        data.append([timestamp, ip_origen, ip_destino, protocolo, tamano_paquete, duracion, bytes_totales, etiqueta])
    
    df_red = pd.DataFrame(data, columns=[
        "timestamp", "ip_origen", "ip_destino", "protocolo", 
        "tamano_paquete", "duracion", "bytes_totales", "etiqueta"
    ])
    return df_red


# ---------- EJECUCIÓN DEL SCRIPT ----------
if __name__ == "__main__":
    # Generar logs
    logs = generar_logs(5000)
    logs.to_csv("../data/logs_simulados.csv", index=False)
    print("✅ Archivo 'logs_simulados.csv' generado en la carpeta data/")

    # Generar secuencias
    secuencias = generar_secuencias(200, 50)
    secuencias.to_csv("../data/secuencias_simuladas.csv", index=False)
    print("✅ Archivo 'secuencias_simuladas.csv' generado en la carpeta data/")

    # Generar patrones de red
    patrones = generar_patrones_red(8000)
    patrones.to_csv("../data/patrones_red.csv", index=False)
    print("✅ Archivo 'patrones_red.csv' generado en la carpeta data/")
