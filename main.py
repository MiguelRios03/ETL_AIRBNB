from config.logging_config import configurar_logging
from src.extraccion.extraccion import Extraccion
from src.transformacion.transformacion import Transformacion
from src.carga.carga import Carga
import logging
import pandas as pd
pd.set_option('display.max_columns', None)
from utils.visualizacion import mostrar_comparacion

# # Extracción (Listo, Laura)-> Transformación (Listo, Juliana) -> Carga : resultado final

# 1. CONFIGURAR LOGGING
configurar_logging()
logging.info("=== INICIO DEL PROCESO ETL ===")

# 2. EXTRACCIÓN
logging.info("Iniciando extracción de datos")

ext = Extraccion()
Listings, Reviews, Calendar = ext.extraer_todo()

print("Listings:", Listings.shape if Listings is not None else "Sin datos")
print("Reviews:", Reviews.shape if Reviews is not None else "Sin datos")
print("Calendar:", Calendar.shape if Calendar is not None else "Sin datos")

logging.info("Extracción completada")

# 3. TRANSFORMACIÓN - LISTINGS

if Listings is not None:
    logging.info("Iniciando transformación de Listings")

    transf_listings = Transformacion(Listings)
    listings_limpio = transf_listings.limpieza_base()
    listings_limpio = transf_listings.limpiar_precio()
    listings_limpio = transf_listings.categorizar_precios()
    listings_limpio = transf_listings.procesar_amenities()   

    logging.info("Transformación de Listings completada")

else:
    logging.warning("No se pudo transformar Listings (datos vacíos)")

# 4. TRANSFORMACIÓN - REVIEWS

if Reviews is not None:
    logging.info("Iniciando transformación de Reviews")

    transf_reviews = Transformacion(Reviews)
    reviews_limpio = transf_reviews.limpieza_base()
    reviews_limpio = transf_reviews.limpiar_comentarios()

    logging.info("Transformación de Reviews completada")
else:
    logging.warning("No se pudo transformar Reviews (datos vacíos)")

# 5. TRANSFORMACIÓN - CALENDAR
if Calendar is not None:
    logging.info("Iniciando transformación de Calendar")

    calendar_before = Calendar.copy()
    transf_calendar = Transformacion(Calendar)
    calendar_limpio = transf_calendar.limpieza_base()
    calendar_limpio = transf_calendar.transformar_fechas("date")
    calendar_limpio = transf_calendar.categorizar_disponibilidad()

    mostrar_comparacion("Calendar", calendar_before, calendar_limpio)

    logging.info("Transformación de Calendar completada")
else:
    logging.warning("No se pudo transformar Calendar (datos vacíos)")

# 6. RESULTADO FINAL (prueba)
print("\n=== RESULTADOS TRANSFORMADOS ===")

if Listings is not None:
    print("Listings limpio:", listings_limpio.shape)

if Reviews is not None:
    print("Reviews limpio:", reviews_limpio.shape)

if Calendar is not None:
    print("Calendar limpio:", calendar_limpio.shape)


print("\n=========================================")

print("\nANTES DE CARGA:")

print("Listings limpio:", None if listings_limpio is None else listings_limpio.shape)
print("Reviews limpio:", None if reviews_limpio is None else reviews_limpio.shape)
print("Calendar limpio:", None if calendar_limpio is None else calendar_limpio.shape)

    # ================== CARGA ==================

print("\nDESPUES DE CARGA:\n")
logging.info("Iniciando fase de carga")

carga = Carga()

# Cargar a SQLite
carga.cargar_a_sqlite(listings_limpio if Listings is not None else None, "Listings")
carga.cargar_a_sqlite(reviews_limpio if Reviews is not None else None, "Reviews")
carga.cargar_a_sqlite(calendar_limpio if Calendar is not None else None, "Calendar")

# Verificar carga
carga.verificar_carga("Listings")
carga.verificar_carga("Reviews")
carga.verificar_carga("Calendar")

# Exportar a Excel
carga.exportar_a_excel(listings_limpio if Listings is not None else None, "listings.xlsx")
carga.exportar_a_excel(reviews_limpio if Reviews is not None else None, "reviews.xlsx")
carga.exportar_a_excel(calendar_limpio if Calendar is not None else None, "calendar.xlsx")

# Cerrar conexión
carga.cerrar_conexion()

logging.info("Fase de carga finalizada")

logging.info("Proceso ETL finalizado correctamente")





