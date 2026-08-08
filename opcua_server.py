import asyncio
from asyncua import Server

async def iniciar_servidor_opcua():
    server = Server()
    await server.init()
    
    # Cambiamos el puerto de 4840 a 4841 para evitar el bloqueo de Windows
    endpoint = "opc.tcp://127.0.0.1:4841/freeopcua/server/"
    server.set_endpoint(endpoint)
    server.set_server_name("Servidor OPC UA - Planta Virtual")

    # Registrar el Namespace de nuestra planta (nos devuelve el índice 2)
    uri = "http://pipeline.ot.it/planta"
    idx = await server.register_namespace(uri)

    # Crear la estructura de Nodos (Objeto -> Variable)
    objects_folder = server.nodes.objects
    tanque = await objects_folder.add_object(idx, "TanqueProceso")
    #Creamos la variable "Temperatura" en la memoria del servidor
    temp_var = await tanque.add_variable(idx, "Temperatura", 25.0)
    await temp_var.set_writable()

    print(f"=== Servidor OPC UA Virtual Encendido ===")
    print(f"Endpoint: {endpoint}")
    print(f"NodeID de Temperatura: {temp_var.nodeid}")
    print("Simulando datos de proceso OT en tiempo real...\n")

    # Iniciar servidor y simular la variación térmica del proceso
    async with server:
        temperatura_simulada = 25.0
        while True:
            await asyncio.sleep(2)
            temperatura_simulada += 0.5
            if temperatura_simulada > 30.0:
                temperatura_simulada = 25.0
                
            await temp_var.write_value(float(temperatura_simulada))
            print(f"[OPC UA SERVER] Nodo {temp_var.nodeid} -> Temp actualizada: {temperatura_simulada:.1f} °C")

if __name__ == "__main__":
    asyncio.run(iniciar_servidor_opcua())