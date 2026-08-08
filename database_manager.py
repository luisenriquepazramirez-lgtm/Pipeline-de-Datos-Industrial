import sqlite3
import pandas as pd

class BaseDatosIndustrial:
    def __init__(self, db_name="planta_industrial.db"):
        self.db_name = db_name
        self._inicializar_tabla()

    def _inicializar_tabla(self):
        """Crea la estructura de la tabla en SQLite si no existe."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS telemetria_plant (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    protocolo TEXT NOT NULL,
                    dispositivo TEXT NOT NULL,
                    variable TEXT NOT NULL,
                    valor REAL NOT NULL,
                    unidad TEXT NOT NULL
                )
            """)
            conn.commit()

    def guardar_dataframe(self, df: pd.DataFrame):
        """Inserta un DataFrame entero de Pandas en la base de datos SQL."""
        if df.empty:
            print("[BD] DataFrame vacío, no hay datos para guardar.")
            return

        with sqlite3.connect(self.db_name) as conn:
            # Convierte la columna timestamp a string ISO para almacenamiento relacional
            df_sql = df.copy()
            df_sql["timestamp"] = df_sql["timestamp"].astype(str)
            
            # append inserta las filas directamente en la tabla
            df_sql.to_sql("telemetria_plant", conn, if_exists="append", index=False)
            print(f"[BD] ¡Éxito! {len(df_sql)} registros insertados en '{self.db_name}'.")

    def consultar_historial(self, limite=10) -> pd.DataFrame:
        """Lee los últimos registros guardados en la base de datos."""
        with sqlite3.connect(self.db_name) as conn:
            query = f"SELECT * FROM telemetria_plant ORDER BY id DESC LIMIT {limite}"
            return pd.read_sql_query(query, conn)


# --- PRUEBA UNITARIA DE PERSISTENCIA SQL ---
if __name__ == "__main__":
    from data_processor import ProcesadorTelemetriaIT

    # 1. Obtenemos el DataFrame procesado desde nuestro módulo de Pandas
    procesador = ProcesadorTelemetriaIT()
    procesador.agregar_lectura("Modbus TCP", "PLC_Generico_01", "Temperatura", 24.5, "°C")
    procesador.agregar_lectura("Siemens S7", "S7_1500_Horno", "Temperatura", 25.4, "°C")
    procesador.agregar_lectura("OPC UA", "TanqueProceso", "Temperatura", 29.8, "°C")
    procesador.agregar_lectura("OPC UA", "TanqueProceso", "Temperatura", 30.2, "°C")

    df_procesado = procesador.obtener_dataframe()

    # 2. Conectamos e insertamos en SQLite
    bd = BaseDatosIndustrial()
    bd.guardar_dataframe(df_procesado)

    # 3. Leemos directamente desde la base de datos para verificar
    print("\n=== REGISTROS EXTRAÍDOS DIRECTAMENTE DESDE LA BASE DE DATOS SQL ===")
    print(bd.consultar_historial())