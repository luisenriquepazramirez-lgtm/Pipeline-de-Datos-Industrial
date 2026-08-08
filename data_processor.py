from datetime import datetime
import pandas as pd

class ProcesadorTelemetriaIT:
    def __init__(self):
        # Lista en memoria que actuará como nuestro "buffer" de ingesta
        self.registros_raw = []

    def agregar_lectura(self, protocolo: str, dispositivo: str, variable: str, valor: float, unidad: str):
        """Recibe datos crudos desde la capa OT y los estandariza."""
        lectura = {
            "timestamp": datetime.now(),
            "protocolo": protocolo,
            "dispositivo": dispositivo,
            "variable": variable,
            "valor": round(float(valor), 2),
            "unidad": unidad
        }
        self.registros_raw.append(lectura)

    def obtener_dataframe(self) -> pd.DataFrame:  # <-- Agregado 'self' aquí
        """Convierte los registros crudos en un DataFrame de Pandas estructurado."""
        df = pd.DataFrame(self.registros_raw)
        return df

    def calcular_kpis(self) -> dict:
        """Calcula métricas clave de desempeño (KPIs) sobre las variables ingresadas."""
        df = pd.DataFrame(self.registros_raw)
        
        if df.empty:
            return {}

        kpis = {
            "total_lecturas": len(df),
            "temp_promedio": df[df["variable"] == "Temperatura"]["valor"].mean(),
            "temp_maxima": df[df["variable"] == "Temperatura"]["valor"].max(),
            "temp_minima": df[df["variable"] == "Temperatura"]["valor"].min(),
            "anomalias_criticas": len(df[df["valor"] > 29.0])  # Alerta si supera los 29 °C
        }
        return kpis


# --- PRUEBA UNITARIA DEL MÓDULO IT ---
if __name__ == "__main__":
    procesador = ProcesadorTelemetriaIT()

    # Simulamos la llegada de lecturas simultáneas desde los 3 protocolos OT
    procesador.agregar_lectura("Modbus TCP", "PLC_Generico_01", "Temperatura", 24.5, "°C")
    procesador.agregar_lectura("Siemens S7", "S7_1500_Horno", "Temperatura", 25.4, "°C")
    procesador.agregar_lectura("OPC UA", "TanqueProceso", "Temperatura", 29.8, "°C")  # Anómala
    procesador.agregar_lectura("OPC UA", "TanqueProceso", "Temperatura", 30.2, "°C")  # Anómala

    print("=== TABLA DE DATOS INTEGRADA (Pandas DataFrame) ===")
    print(procesador.obtener_dataframe())

    print("\n=== METRICAS Y KPIS CALCULADOS ===")
    metricas = procesador.calcular_kpis()
    for kpi, valor in metricas.items():
        print(f"-> {kpi}: {valor}")