import sqlite3
import datetime

DB_FILE = "axis_memory.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
        category TEXT DEFAULT 'general',
        input TEXT,
        response TEXT
    )
    """)
    conn.commit()
    conn.close()

def store_memory(input_text, response_text, category="general"):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO memory (category, input, response) VALUES (?, ?, ?)",
              (category, input_text, response_text))
    conn.commit()
    conn.close()

def recall_memory(keyword=None, limit=5):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    if keyword:
        query = "SELECT timestamp, input, response FROM memory WHERE input LIKE ? OR response LIKE ? ORDER BY timestamp DESC LIMIT ?"
        c.execute(query, (f"%{keyword}%", f"%{keyword}%", limit))
    else:
        c.execute("SELECT timestamp, input, response FROM memory ORDER BY timestamp DESC LIMIT ?", (limit,))
    results = c.fetchall()
    conn.close()
    return results
