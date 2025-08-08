import requests
import time
from datetime import datetime
import schedule
import psycopg2


# Anruf von daten using API for a given city (this can be change by need)
API_KEY = "fbd84f0977ef6dd94d3d3e157c30e996"
stadt = "Goslar"
URL = f"http://api.openweathermap.org/data/2.5/weather?q={stadt}&appid={API_KEY}&units=metric"


# function to collect the data from the api
def automatik_abruf():
    response = requests.get(URL)
    data = response.json()

    zeitstempel = datetime.utcnow()
    temperature = data["main"]["temp"]
    wetterbeschreibung = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]

# connection to a aws Postgres database to store the information collect
    conn = psycopg2.connect(
        host="host",
        port="5432",
        dbname="postgres",
        user="user",
        password="assword"
    )
    print("Verbindung erfolgreich")

    cur = conn.cursor()

# create a table to a database
    cur.execute("""
    CREATE TABLE IF NOT EXISTS wetter_data (
        id SERIAL PRIMARY KEY,
        stadt VARCHAR(100),
        temperature REAL,
        humudity INTEGER,
        wetterbeschreibung TEXT,
        zeitstempel TIMESTAMPTZ"""
    )
    
# Insert values to it
    cur.execute(""" 
            INSERT INTO wetter_data (stadt, temperature, humudity, wetterbeschreibung, zeitstempel)
            VALUES (%s, %s, %s, %s, %s)
    """, (stadt, temperature, humidity, wetterbeschreibung, zeitstempel))
   
    print(" neue Daten wurden richtig gespeichert!!!!!!")

# delete the data each 1hour auomaticaly
    cur.execute("""DELETE FROM wetter_data WHERE zeitstempel < NOW() - INTERVAL '1 hour' """)

    conn.commit()
    cur.close()
    conn.close()

    print(" neue Daten wurden richtig gespeichert!!!!!!")


schedule.every(2).minutes.do(automatik_abruf)

while True:
    schedule.run_pending()
    time.sleep(1)
