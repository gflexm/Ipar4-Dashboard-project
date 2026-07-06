import sqlite3
import random
import time
from datetime import datetime

# OOP Szemlélet: Külön osztály az adatbázis kezelésére
class DatabaseManager:
    def __init__(self, db_name="factory.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        # SQL tudás bemutatása
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sensor_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                machine_id TEXT,
                temperature REAL,
                timestamp DATETIME
            )
        ''')
        self.conn.commit()

    def insert_data(self, machine_id, temp, timestamp):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO sensor_data (machine_id, temperature, timestamp) 
            VALUES (?, ?, ?)
        ''', (machine_id, temp, timestamp))
        self.conn.commit()

# OOP Szemlélet: Külön osztály a gépek reprezentálására
class Machine:
    def __init__(self, machine_id, base_temp):
        self.machine_id = machine_id
        self.base_temp = base_temp

    def get_temperature(self):
        # Szimuláljuk a hőmérséklet ingadozását
        return round(self.base_temp + random.uniform(-3.0, 6.0), 2)

if __name__ == "__main__":
    db = DatabaseManager()
    
    # Létrehozunk két szimulált gépet
    machine_a = Machine("Gép_Alpha", base_temp=75.0)
    machine_b = Machine("Gép_Beta", base_temp=60.0)
    
    machines = [machine_a, machine_b]

    print("Szenzorok indítása... (Állítsd le Ctrl+C-vel)")
    try:
        while True:
            for machine in machines:
                temp = machine.get_temperature()
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                db.insert_data(machine.machine_id, temp, now)
                print(f"[{now}] {machine.machine_id} hőmérséklete: {temp} °C")
            
            time.sleep(2) # Két másodpercenként generálunk adatot
    except KeyboardInterrupt:
        print("Adatgenerálás leállítva.")
