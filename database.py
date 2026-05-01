import sqlite3
import pandas as pd
from datetime import datetime


def init_db():
    conn = sqlite3.connect('cyber_security.db')
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS alerts 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  timestamp TEXT, 
                  source_ip TEXT, 
                  threat_type TEXT, 
                  confidence REAL)''')
    conn.commit()
    conn.close()


def log_alert(ip, threat, confidence):
    conn = sqlite3.connect('cyber_security.db')
    c = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO alerts (timestamp, source_ip, threat_type, confidence) VALUES (?, ?, ?, ?)",
              (now, ip, threat, confidence))
    conn.commit()
    conn.close()


def get_logs():
    conn = sqlite3.connect('cyber_security.db')

    df = pd.read_sql_query(
        "SELECT timestamp as 'Time', source_ip as 'Source IP', threat_type as 'Attack Type', confidence as 'AI Confidence' FROM alerts ORDER BY id DESC", conn)
    conn.close()
    return df
