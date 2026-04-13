import sqlite3

conn = sqlite3.connect("airbnb_analitica.db")
cursor = conn.cursor()

# Ver tablas
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tablas:", cursor.fetchall())

# Contar registros
for tabla in ["listings", "reviews", "calendar"]:
    try:
        cursor.execute(f"SELECT COUNT(*) FROM {tabla}")
        print(f"{tabla}:", cursor.fetchone()[0])
    except:
        print(f"{tabla}: no existe")

conn.close()