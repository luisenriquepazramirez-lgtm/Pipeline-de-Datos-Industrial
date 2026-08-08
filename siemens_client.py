import time
from datetime import datetime
import snap7
from snap7.util import set_real, get_real

def iniciar_pipeline_siemens():
    client = snap7.client.Client()
    
    print("Conectando al PLC Siemens virtual...")
    client.connect("127.0.0.1", 0, 1)
    
    # --- PASO 1: PREPARACIÓN (Inyección del dato simulado de campo) ---
    # Leemos la memoria actual, inyectamos 25.4 °C y la guardamos en el PLC
    memoria_inicial = client.db_read(db_number=1, start=0, size=10)
    set_real(memoria_inicial, 0, 25.4)
    client.db_write(db_number=1, start=0, data=memoria_inicial)
    print("Dato de prueba (25.4 °C) inyectado en el DB1 del PLC.\n")
    
    # --- PASO 2: BUCLE DE CAPTURA OT (Polling continuo) ---
    print("Iniciando captura continua de telemetría (Presiona Ctrl + C para detener)...")
    
    try:
        while True:
            # Captura de bytes desde la red
            data_leida = client.db_read(db_number=1, start=0, size=10)
            
            # Decodificación OT -> IT
            temperatura = get_real(data_leida, byte_index=0)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Impresión de telemetría estructurada
            print(f"[{timestamp}] SIEMENS S7-1500 (DB1) -> Temp Horno: {temperatura:.1f} °C")
            
            # Intervalo de consulta (2 segundos)
            time.sleep(2)
            
    except KeyboardInterrupt:
        client.disconnect()
        print("\n[INFO] Conexión cerrada y captura detenida correctamente.")

if __name__ == "__main__":
    iniciar_pipeline_siemens()