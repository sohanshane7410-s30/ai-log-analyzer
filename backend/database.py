import sqlite3

DB_NAME = "incidents.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incidents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        severity TEXT,
        summary TEXT,
        root_cause TEXT
    )
    """)

    conn.commit()
    conn.close()