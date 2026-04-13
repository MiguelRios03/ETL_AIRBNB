from pymongo import MongoClient
from pymongo.errors import PyMongoError
import pandas as pd
from config.logging_config import configurar_logging#import logging
from typing import Optional
import logging
#aqui se configuran los logs

# logging.basicConfig(
#     filename='logs.log',
#     level=logging.INFO,
#     format='%(asctime)s - %(levelname)s - %(message)s'
# )


class Extraccion:
    #esta clase es para gestionar la extracción de datos desde MongoDB

    def __init__(self, uri: str = "mongodb://localhost:27017/", db_name: str = "Airbnb"):
        #aqui se inicializa la conexion a MongoDB
        self.uri = uri
        self.db_name = db_name

        #  manejo de errores en conexión
        try:
            self.db = self.conectar_mongodb()
        except Exception:
            logging.exception("Error en inicialización de conexión MongoDB")
            self.db = None

    def conectar_mongodb(self) -> Optional[MongoClient]:
        #se establece conexion con MongoDB
        try:
            client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
            client.admin.command("ping")
            db = client[self.db_name]
            logging.info(f"Conexión exitosa a MongoDB: {self.db_name}")
            return db

        except PyMongoError:
            logging.exception("Error de conexión a MongoDB")  # stacktrace completo
            return None

        except Exception:
            logging.exception("Error inesperado en conectar_mongodb")
            return None

    def validar_df(self, df: Optional[pd.DataFrame]) -> bool:
        #se valida que el DataFrame no este vacio
        try:
            return df is not None and not df.empty
        except Exception:
            logging.exception("Error validando DataFrame")
            return False

    def extraer_coleccion(self, nombre_coleccion: str, limite: Optional[int] = None) -> Optional[pd.DataFrame]:
        #extrae datos de una coleccion y los convierte en DataFrame
        try:

            # validación de conexión
            if self.db is None:
                logging.error("No hay conexión a MongoDB")
                return None

            coleccion = self.db[nombre_coleccion]

            if limite:
                datos = list(coleccion.find().limit(limite))
            else:
                datos = list(coleccion.find())

            df = pd.DataFrame(datos)

            if self.validar_df(df):
                logging.info(f"{nombre_coleccion}: {len(df)} registros extraídos")
                return df

            logging.warning(f"{nombre_coleccion}: colección vacía")
            return None

        except Exception:
            logging.exception(f"Error al extraer {nombre_coleccion}") 
            return None

    '''extrae las colecciones principales 10000 porque en local terminaban habiendo problemas de RAM
    def extraer_todo(self, limite: Optional[int] = 10000): '''

    # def extraer_todo(self):    
    #     listings = self.extraer_coleccion("Listings")
    #     reviews = self.extraer_coleccion("Reviews")
    #     calendar = self.extraer_coleccion("Calendar")

    #     return listings, reviews, calendar

    def extraer_todo(self):    
        try:
            listings = self.extraer_coleccion("Listings", 20000)
            reviews = self.extraer_coleccion("Reviews", 20000)
            calendar = self.extraer_coleccion("Calendar", 20000)

            logging.info("Extracción completa de todas las colecciones finalizada")

            return listings, reviews, calendar

        except Exception:
            logging.exception("Error en extraer_todo")
            return None, None, None