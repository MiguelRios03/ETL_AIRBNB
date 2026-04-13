#ETL Airbnb - Buenos Aires

## Descripción del proyecto

Este proyecto implementa un proceso ETL (Extracción, Transformación y Carga) utilizando datos de Airbnb de Buenos Aires.

El objetivo es extraer datos desde MongoDB, transformarlos para mejorar su calidad y cargarlos en SQLite y archivos Excel para análisis posterior.

---

## Tecnologías utilizadas

* Python
* MongoDB
* SQLite
* Pandas
* Jupyter Notebook

---

## Instrucciones de instalación

### 1. Clonar repositorio

git clone <URL_DEL_REPO>
cd etl_airbnb

---

### 2. Crear entorno virtual

Dentro del proyecto, ejecuta:

python -m venv venv

Esto creará una carpeta venv con el entorno aislado.

Luego, activar:
venv\Scripts\activate

---

### 3. Instalar dependencias

Con el entorno activo, instala las librerías:

pip install -r requirements.txt

---

### 4. Configurar MongoDB

Asegúrate de tener MongoDB instalado y en ejecución.

Verificar servicio:

net start MongoDB en PowerShell

Luego, debes cargar los datasets (listings.csv, reviews.csv, calendar.csv) en MongoDB usando un script como:

python config/carga_inicial.py

Esto creará la base de datos Airbnb con las colecciones necesarias.

---

### 5. Ejecutar el proceso ETL

Ejecuta el archivo principal:

python main.py

### 6. Resultados esperados
Al ejecutar el ETL se generarán:

Base de datos SQLite: airbnb_analitica.db
Archivos Excel:
listings.xlsx
reviews.xlsx
calendar.xlsx
Logs del proceso en la carpeta logs/

### 7. Verificación

En consola se mostrará algo como:

Listings: (20000, 86)
Reviews: (20000, 7)
Calendar: (20000, 8)

Y posteriormente los datos transformados y cargados.


##  Flujo ETL

### Extracción

* Conexión a MongoDB
* Lectura de colecciones: Listings, Reviews, Calendar

### Transformación

* Limpieza de datos
* Normalización de precios
* Conversión de fechas
* Variables derivadas

### Carga

* Inserción en SQLite
* Exportación a Excel
* Verificación de registros

---

## Ejemplo de ejecución

Listings: (20000, 86)
Reviews: (20000, 7)
Calendar: (20000, 8)

---

##  Integrantes

* Juliana Gomez Legarda → Transformación / Integración
* Laura Rojas → Extracción
* Miguel Angel Rios → Carga

---

## 📌 Notas

* Se utilizó MongoDB como fuente de datos
* SQLite como base analítica
* Se implementó logging para seguimiento del proceso
