import asyncio  # Contrata al gestor que sabe esperar llamadas de red sin congelar el programa
from pymodbus.server import StartAsyncTcpServer  # Trae la central telefónica para recibir conexiones TCP
from pymodbus.datastore import (
    ModbusSequentialDataBlock,  # Trae el estante con los cajones numerados
    ModbusDeviceContext,        # Trae la caja del dispositivo (el PLC individual)
    ModbusServerContext         # Trae al supervisor general del servidor
)

async def run_server():  # Define la receta de cómo funcionará nuestro PLC virtual
    # 1. Crea el estante de cajones desde la casilla 1 con valores simulados
    store = ModbusSequentialDataBlock(1, [100, 200, 300, 400, 500])
    
    # 2. Guarda el estante dentro de la caja del equipo en la sección Holding Registers (hr)
    device = ModbusDeviceContext(hr=store)
    
    # 3. Le entrega la caja del equipo al supervisor central
    context = ModbusServerContext(device, single=True)
    
    # Muestra el mensaje de confirmación en la pantalla de la terminal
    print("Servidor Modbus TCP activo en 127.0.0.1:5020...")
    
    # Conecta la línea de red a la dirección local (127.0.0.1) en el puerto 5020 y escucha peticiones
    await StartAsyncTcpServer(context, address=("127.0.0.1", 5020))

if __name__ == "__main__":  # Comprueba si estamos ejecutando este archivo directamente
    asyncio.run(run_server())  # Presiona el pedal de arranque de todo el sistema

#Observacion
'''
Analogía: Imagina a un mesero parado en la barra de un restaurante. Él no persigue a los clientes por 
la calle; simplemente se queda ahí parado, atento y escuchando.

Cuando llega un cliente (que puede ser tu script modbus_client.py, un sistema SCADA o QModMaster) 
y le pregunta: "¿Qué hay en los casilleros 1 al 5?", el mesero (tu servidor) responde entregando 
la lista: [100, 200, 300, 400, 500].
'''