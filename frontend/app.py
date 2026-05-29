from flask import Flask
import requests
import mysql.connector

app = Flask(__name__)

# =========================
# HOME
# =========================

@app.route('/')
def home():

    return """
    <h1>Proyecto Docker Microservicios</h1>

    <a href='/api-clima'>
        <button>Consultar API Externa</button>
    </a>

    <br><br>

    <a href='/mysql'>
        <button>Consultar MySQL Nube</button>
    </a>
    """

# =========================
# API EXTERNA
# =========================

@app.route('/api-clima')
def api_clima():

    url = "https://api.open-meteo.com/v1/forecast?latitude=4.71&longitude=-74.07&current_weather=true"

    response = requests.get(url)

    return response.json()

# =========================
# MYSQL
# =========================

@app.route('/mysql')
def mysql_nube():

    try:

        conexion = mysql.connector.connect(
            host='host.docker.internal',
            port=3307,
            user='usuario',
            password='pass123',
            database='proyecto_docker'
        )

        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM sensores")

        datos = cursor.fetchall()

        conexion.close()

        return {"datos": datos}

    except Exception as e:

        return {"error": str(e)}

# =========================
# MAIN
# =========================

if __name__ == '__main__':

    app.run(
        host='0.0.0.0',
        port=5000
    )

