import asyncio
from datetime import datetime
from asyncua import Client

async def capturar_telemetria_opcua():
    # 1. Dirección del Endpoint del Servidor
    url = "opc.tcp://127.0.0.1:4841/freeopcua/server/"
    
    # 2. Conexión asíncrona mediante el gestor de contexto 'async with'
    async with Client(url=url) as client:
        print("Conectado exitosamente al Servidor OPC UA.")
        
        # 3. Apuntamos al NodeID específico de la variable 'Temperatura' (ns=2;i=2)
        nodo_temperatura = client.get_node("ns=2;i=2")
        
        print("Iniciando captura continua OPC UA (Presiona Ctrl + C para detener)...\n")
        
        # 4. Bucle Polling de captura continua
        while True:
            # Leemos el valor del nodo directamente (asyncua entrega el float listo)
            temperatura = await nodo_temperatura.read_value()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            print(f"[{timestamp}] OPC UA (ns=2;i=2) -> Temp Tanque: {temperatura:.1f} °C")
            
            # Pausa asíncrona de 2 segundos
            await asyncio.sleep(2)

if __name__ == "__main__":
    try:
        asyncio.run(capturar_telemetria_opcua())
    except KeyboardInterrupt:
        print("\nCaptura OPC UA detenida correctamente.")