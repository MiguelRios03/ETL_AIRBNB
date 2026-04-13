import sqlite3
import pandas as pd
import logging
from typing import Optional

class Carga:
    """
    Clase encargada de la fase de Carga del proceso ETL.

    Permite:
    - Guardar datos en SQLite
    - Exportar datos a Excel
    - Verificar la carga
    """

    def __init__(self, db_path: str = "airbnb_analitica.db"):
        """
        Inicializa la conexión a SQLite.

        :param db_path: Ruta del archivo SQLite
        """
        self.db_path = db_path

        try:
            self.conn = sqlite3.connect(self.db_path)
            logging.info(f"Conectado a SQLite: {db_path}")
        except Exception:
            logging.exception("Error al conectar a SQLite")
            self.conn = None

    # ================== CARGA A SQLITE ==================

    def cargar_a_sqlite(self, df: Optional[pd.DataFrame], nombre_tabla: str):
        """
        Inserta un DataFrame en una tabla SQLite.

        :param df: DataFrame a insertar
        :param nombre_tabla: Nombre de la tabla destino
        """
        try:
            if df is None or df.empty:
                logging.warning(f"No hay datos para cargar en {nombre_tabla}")
                return

            filas = len(df)

            df.to_sql(nombre_tabla, self.conn, if_exists="replace", index=False)

            logging.info(f"{filas} registros cargados en la tabla {nombre_tabla}")

        except Exception:
            logging.exception(f"Error al cargar datos en {nombre_tabla}")

    # ================== EXPORTAR A EXCEL ==================

    def exportar_a_excel(self, df: Optional[pd.DataFrame], nombre_archivo: str):
        """
        Exporta un DataFrame a archivo Excel (.xlsx)

        :param df: DataFrame a exportar
        :param nombre_archivo: Nombre del archivo Excel
        """
        try:
            if df is None or df.empty:
                logging.warning(f"No hay datos para exportar a {nombre_archivo}")
                return

            df.to_excel(nombre_archivo, index=False)

            logging.info(f"Datos exportados a Excel: {nombre_archivo}")

        except Exception:
            logging.exception(f"Error al exportar a Excel: {nombre_archivo}")

    # ================== VERIFICACIÓN ==================

    def verificar_carga(self, nombre_tabla: str):
        """
        Verifica cuántos registros se cargaron en SQLite.

        :param nombre_tabla: Nombre de la tabla
        """
        try:
            cursor = self.conn.cursor()

            # 🔍 Verificar si la tabla existe
            cursor.execute(f"""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='{nombre_tabla}'
            """)

            existe = cursor.fetchone()

            if not existe:
                logging.warning(f"La tabla {nombre_tabla} no existe")
                print(f"Tabla {nombre_tabla}: NO EXISTE")
                return

            # 🔢 Contar registros
            cursor.execute(f"SELECT COUNT(*) FROM {nombre_tabla}")
            cantidad = cursor.fetchone()[0]

            logging.info(f"Tabla {nombre_tabla} tiene {cantidad} registros")
            print(f"Tabla {nombre_tabla}: {cantidad} registros")

        except Exception:
            logging.exception(f"Error verificando tabla {nombre_tabla}")


    # ================== CIERRE ==================

    def cerrar_conexion(self):
        """
        Cierra la conexión a la base de datos.
        """
        try:
            if self.conn:
                self.conn.close()
                logging.info("Conexión a SQLite cerrada")

        except Exception:
            logging.exception("Error cerrando conexión SQLite")