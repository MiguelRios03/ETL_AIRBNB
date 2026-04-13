from pymongo import MongoClient
import pandas as pd

# Conexión
client = MongoClient("mongodb://localhost:27017/")
db = client["Airbnb"]

# Cargar CSV (Se debe ajustar la ruta con la correcta de los archivos)
Listings = pd.read_csv(r"C:\Users\mrios\Desktop\listings.csv")
Reviews = pd.read_csv(r"C:\Users\mrios\Desktop\reviews.csv")
Calendar = pd.read_csv(r"C:\Users\mrios\Desktop\BI\src\extraccion\dec\Copia de calendar.csv")

# Insertar datos
db["Listings"].insert_many(Listings.to_dict("records"))
db["Reviews"].insert_many(Reviews.to_dict("records"))
db["Calendar"].insert_many(Calendar.to_dict("records"))

print("Datos cargados correctamente")