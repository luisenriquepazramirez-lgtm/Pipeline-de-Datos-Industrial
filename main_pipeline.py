import time
from datetime import datetime
from data_processor import ProcesadorTelemetriaIT
from database_manager import BaseDatosIndustrial

def ejecutar_pipeline_industrial():
    print("==========================================================")
    print("   INICIANDO PIPELINE DE DATOS INDUSTRIAL (OT / IT / SQL) ")
    print("==========================================================\n")
    
    # 1. Inicializamos el procesador Pandas y la Base de Datos SQLite
    procesador = ProcesadorTelemetriaIT()
    bd = BaseDatosIndustrial()

    # 2. Bucle principal del Pipeline (Simulación de Ingesta Continua)
    ciclo = 1
    try:
        while ciclo <= 3:  # Correrá 3 ciclos de ingesta para prueba de concepto
            print(f"--- [CICLO DE INGESTA #{ciclo}] - {datetime.now().strftime('%H:%M:%S')} ---")
            
            # --- FASE 1: EXTRAER (Simulación de lecturas multiprotocolo OT) ---
            # En producción real, aquí se llaman las funciones client.db_read() o read_value()
            procesador.agregar_lectura("Modbus TCP", "PLC_Linea1_Faja", "Temperatura", 24.0 + ciclo, "°C")
            procesador.agregar_lectura("Siemens S7", "S71500_Horno01", "Temperatura", 25.0 + (ciclo * 1.2), "°C")
            procesador.agregar_lectura("OPC UA", "Tanque_Mezclador", "Temperatura", 28.0 + (ciclo * 0.8), "°C")
            
            print("[ETL] Lecturas OT capturadas y normalizadas.")
            
            # --- FASE 2: TRANSFORMAR (Pandas DataFrame + KPIs) ---
            df_actual = procesador.obtener_dataframe()
            kpis = procesador.calcular_kpis()
            
            print(f"[ETL] KPIs de Planta -> Promedio: {kpis['temp_promedio']:.2f} °C | Max: {kpis['temp_maxima']:.2f} °C | Anomalías: {kpis['anomalias_criticas']}")
            
            # --- FASE 3: CARGAR (Persistencia SQL) ---
            bd.guardar_dataframe(df_actual)
            
            # Limpiamos el buffer para el siguiente ciclo
            procesador.registros_raw.clear()
            
            ciclo += 1
            print("Pausa de 3 segundos...\n")
            time.sleep(3)

        print("==========================================================")
        print("   RESUMEN FINAL: DATOS ALMACENADOS EN BASE DE DATOS SQL   ")
        print("==========================================================")
        historial_completo = bd.consultar_historial(limite=15)
        print(historial_completo.to_string(index=False))

    except KeyboardInterrupt:
        print("\nPipeline detenido por el usuario.")

if __name__ == "__main__":
    ejecutar_pipeline_industrial()