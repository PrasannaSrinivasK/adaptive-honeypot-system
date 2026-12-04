import sqlite3
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "logs.db")

def log_event(ip, username, password, command, session_time, request_count, attack_type):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        time TEXT,
        ip TEXT,
        username TEXT,
        password TEXT,
        command TEXT,
        session_time REAL,
        request_count INTEGER,
        attack_type TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO logs (time, ip, username, password, command, session_time, request_count, attack_type)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        str(datetime.now()),
        ip,
        username,
        password,
        command,
        session_time,
        request_count,
        attack_type
    ))

    conn.commit()
    conn.close()
