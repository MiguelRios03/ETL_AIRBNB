import pandas as pd
import logging
from typing import Optional

class Transformacion:
    """
    Esta clase se encarga de realizar el proceso de transformación de datos.
    Su objetivo es limpiar, normalizar y estructurar los datos.
    """

    def __init__(self, df: Optional[pd.DataFrame]):
        """
        Recibe un DataFrame que contiene los datos extraídos desde MongoDB
        y lo guarda como atributo de la clase para poder transformarlo.
        """
        self.df = df

    # ==========   LIMPIEZA BASE DE LA BASE DE DATOS ==========

    
    def limpieza_base(self):
        """
        Este método realiza la limpieza inicial del DataFrame.

        Pasos:
        - Elimina la columna _id que viene de MongoDB
        - Convierte listas y diccionarios a string (para evitar errores)
        - Elimina registros duplicados
        - Elimina valores nulos
        """
        try:
            if self.df is None:
                logging.error("El DataFrame está vacío en limpieza_base")
                return None
           
            filas_antes = len(self.df)  # número de filas antes de limpiar

            # Eliminamos la columna _id (no es necesaria para análisis)
            self.df.drop(columns=['_id'], inplace=True, errors='ignore')

            # Convertimos estructuras complejas (listas/dicts) a string
            for col in self.df.columns:
                self.df[col] = self.df[col].apply(
                    lambda x: str(x) if isinstance(x, (list, dict)) else x
                )

            # Detectamos y eliminamos duplicados
            duplicados = self.df.duplicated().sum()
            self.df.drop_duplicates(inplace=True)

            # Detectamos valores nulos y los eliminamos
            nulos = self.df.isnull().sum().sum()
            self.df.dropna(inplace=True)
            
            filas_despues = len(self.df) # número de filas después de la limpieza

            # Registramos en logs lo que ocurrió durante la limpieza
            logging.info("Limpieza base ejecutada correctamente")
            logging.info(f"Filas antes: {filas_antes} | Filas después: {filas_despues}")
            logging.info(f"Duplicados eliminados: {duplicados}")
            logging.info(f"Valores nulos eliminados: {nulos}")

            return self.df

        except Exception:
            logging.exception("Error en el método limpieza_base")
            return None


    # TRANSFORMACIÓN DE FECHAS

    def transformar_fechas(self, columna_fecha: str):
        """ Este método convierte una columna de feechas al formato datetime
        y genera nuevas variables derivadas para análisis.
        Variables generadas:- año - mes - día - trimestre """
        try:
            # Convertimos la columna a formato fecha
            self.df[columna_fecha] = pd.to_datetime(self.df[columna_fecha])

            # Creamos nuevas columnas derivadas
            self.df["anio"] = self.df[columna_fecha].dt.year
            self.df["mes"] = self.df[columna_fecha].dt.month
            self.df["dia"] = self.df[columna_fecha].dt.day
            self.df["trimestre"] = self.df[columna_fecha].dt.quarter

            logging.info(f"Fechas transformadas correctamente desde {columna_fecha}")

            return self.df

        except Exception:
            logging.exception("Error en transformar_fechas")
            return None


    # LIMPIEZA DE PRECIO

    def limpiar_precio(self, columna="price"):
        """La idea de este método es normalizar la columna de precios.
        - Elimina símbolos como $ y ','   y convierte el valor a tipo numérico (float) """
        try:
            if columna in self.df.columns:
                self.df[columna] = (
                    self.df[columna]
                    .astype(str)
                    .str.replace("$", "", regex=False)
                    .str.replace(",", "", regex=False)
                    .astype(float)
                )

                logging.info("Columna price normalizada correctamente")

            return self.df

        except Exception:
            logging.exception("Error en limpiar_precio")
            return None


    # CATEGORIZACIÓN DE PRECIOS

    def categorizar_precios(self):
        """ en este metodo creamos una nueva columna que clasifica los precios
        en rangos para facilitar el análisis.
        Ejemplo:- Bajo- Medio- Alto"""
        try:
            if "price" in self.df.columns:
                self.df["categoria_precio"] = pd.cut(
                    self.df["price"],
                    bins=[0, 50, 100, 200, 500, 1000],
                    labels=["Muy bajo", "Bajo", "Medio", "Alto", "Muy alto"]
                )

                logging.info("Precios categorizados correctamente")

            return self.df

        except Exception:
            logging.exception("Error en categorizar_precios")
            return None
        


    # LIMPIEZA DE COMENTARIOS
    def limpiar_comentarios(self):
        """Este método limpia texto en la columna comments,
        eliminando caracteres HTML o saltos de línea."""
        try:
            if "comments" in self.df.columns:
                self.df["comments"] = (
                    self.df["comments"]
                    .str.replace(r"<br/>", " ", regex=True)
                    .str.replace(r"\r", " ", regex=True)
                )

                logging.info("Comentarios limpiados correctamente")

            return self.df

        except Exception:
            logging.exception("Error en limpiar_comentarios")
            return None
        


    # PROCESAMIENTO DE AMENITIES
    def procesar_amenities(self):
        """   Este método convierte listas de amenities en texto plano"""
        try:
            if "amenities" in self.df.columns:
                self.df["amenities"] = self.df["amenities"].apply(
                    lambda x: ", ".join(x) if isinstance(x, list) else x
                )

                logging.info("Amenities procesados correctamente")

            return self.df

        except Exception:
            logging.exception("Error en procesar_amenities")
            return None
        

    # CATEGORIZACIÓN DE DISPONIBILIDAD
    def categorizar_disponibilidad(self):
        """  Convierte valores booleanos de disponibilidad en texto legible:
        True a Disponible y False a No diponible"""
        try:
            if "available" in self.df.columns:
                self.df["disponibilidad"] = self.df["available"].map({
                    True: "Disponible",
                    False: "No disponible"
                })

                logging.info("Disponibilidad categorizada correctamente")

            return self.df

        except Exception:
            logging.exception("Error en categorizar_disponibilidad")
            return None


    # RESULTADO FINAL
    def obtener_df_final(self):
        """Retorna el DataFrame final ya transformado.     
              Este es el resultado listo para análisis o carga la cual es nuestra parte #3
        """
        logging.info("DataFrame final transformado")
        return self.df