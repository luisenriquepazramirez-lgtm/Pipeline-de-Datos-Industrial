import time
'''Le estamos diciendo a python: "Trae del almcaen de herramienta (pymodbus)"
el modelo de un telefono industrial (ModbusTcpClient) para poder hacer
llamadas por red Modbus'''
from pymodbus.client import ModbusTcpClient
from datetime import datetime

def leer_holding_registers(ip,port,address,count):
    '''
    ¿Qué significa? Estamos creando una receta reutilizable (función). Para que funcione, necesitamos 
    que quien la use nos dé 4 datos mínimos:
    ip: La dirección de la casa/equipo (ej. "127.0.0.1").
    port: La puerta de entrada (en Modbus casi siempre es el puerto 502).
    address: El número de casillero o estante que queremos leer (ej. la dirección 0).
    count: Cuántos estantes seguidos queremos revisar (ej. leer 5 casilleros).
    '''
    client = ModbusTcpClient(ip, port=port)  #Configuramos nuestro teléfono con la IP y el puerto marcados.
    client.connect()  #Marcamos el número e iniciamos la llamada
    response = client.read_holding_registers(address=address, count=count) #Por el teléfono le decimos al operador: "Por favor, lee los casilleros comenzando desde address hasta completar count registros. Ah, y habla con el equipo número 1
    client.close() #Colgamos el teléfono. En redes OT es fundamental colgar para no saturar las conexiones del PLC.
    return response.registers #Entregamos la lista de valores leído a quien llamó a la función

if __name__ == "__main__":
    IP_PLC = "127.0.0.1" #Direccion de la IP local 
    PUERTO = 5020 #Puerto de red de nuestro PLC virtual

    print("Iniciando captura continua de datos OT (Presiona Ctrl + C para detener)...")
    while True:
        # 1. Llama a tu función para leer 5 registros a partir de la dirección 0
        # Leemos desde la dirección 1 un total de 5 registros consecutivamente
        datos = leer_holding_registers(ip=IP_PLC, port=PUERTO, address=0, count=4)

        #2. Obtenemos la fecha y hora actual
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 3. Escalado a Unidades de Ingeniería (operaciones matemáticas sobre la lista)
        temperatura = datos[0]/10.0
        presion = datos[1]/10.0
        nivel = datos[2]

        # 4. Impresión formateada de telemetría industrial
        print(f"[{timestamp}] TELEMETRÍA -> Temp: {temperatura} °C | Presión: {presion} bar | Nivel: {nivel} %")

        # 5. Espera 2 segundos antes de la siguiente consulta
        time.sleep(2)



    
    
    