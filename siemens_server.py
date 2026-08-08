import snap7
import time
from snap7.type import SrvArea

def iniciar_servidor_siemens():
    # 1. Instanciamos el cerebro de nuestro PLC Siemens virtual
    servidor = snap7.server.Server()
    
    # 2. Creamos la memoria en bruto (un arreglo de 10 bytes llenos de ceros)
    # Aquí es donde luego el Cliente leerá la Temperatura o la Presión
    memoria_db1 = bytearray(100)
    
    # 3. Registramos esa memoria en el servidor.
    # srvArea.DB es el código interno que le dice al PLC: "Esto es un Data Block"
    # El '1' indica que será el DB1.
    servidor.register_area(SrvArea.DB, 1, memoria_db1)
    
    # 4. Encendemos el servidor (por defecto, Siemens usa el puerto 102)
    servidor.start_to("127.0.0.1")
    print("PLC Siemens virtual encendido. Escuchando en el puerto 102...")
    
    # 5. Bucle infinito para mantener el PLC encendido hasta que presionemos Ctrl+C
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        servidor.stop()
        print("\nPLC Siemens apagado correctamente.")

if __name__ == "__main__":
    iniciar_servidor_siemens()