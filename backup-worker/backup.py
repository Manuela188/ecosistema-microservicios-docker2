import time
import mysql.connector
import json
from datetime import datetime

while True:
    try:
        conexion = mysql.connector.connect(
            host="34.68.168.94",
            port=3307,
            user="usuario",
            password="pass123",
            database="proyecto"
        )

        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM sensores")

        datos = cursor.fetchall()

        backup = {
            "fecha": str(datetime.now()),
            "datos": datos
        }

        with open("/data/backup.json", "w") as archivo:
            json.dump(backup, archivo)

        print("Backup realizado correctamente")

    except Exception as e:
        print("Error:", e)

    time.sleep(600)
