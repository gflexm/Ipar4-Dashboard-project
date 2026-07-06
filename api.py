from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

app = FastAPI()

# CORS engedélyezése, hogy a frontendünk tudjon kommunikálni az API-val
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db_connection():
    conn = sqlite3.connect("factory.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/api/sensor-data")
def read_sensor_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    # SQL lekérdezés: a legutóbbi 20 adatot kérjük le gépenként (időrendben)
    cursor.execute('''
        SELECT machine_id, temperature, timestamp 
        FROM sensor_data 
        ORDER BY timestamp DESC 
        LIMIT 40
    ''')
    rows = cursor.fetchall()
    conn.close()
    
    # Adatok formázása a frontend számára
    data = []
    for row in rows:
        data.append({
            "machine_id": row["machine_id"],
            "temperature": row["temperature"],
            "timestamp": row["timestamp"]
        })
    
    # Mivel DESC (csökkenő) sorrendben kértük, megfordítjuk, hogy a grafikonon balról jobbra haladjon az idő
    return list(reversed(data))
