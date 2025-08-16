import sqlite3
from pathlib import Path

DB_PATH = Path("stickers.db")

def init_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS used (url TEXT PRIMARY KEY, phash TEXT)")
    con.commit()
    con.close()

def already_used(url):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT 1 FROM used WHERE url=?", (url,))
    found = cur.fetchone()
    con.close()
    return found is not None

def mark_used(url, phash):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("INSERT OR IGNORE INTO used (url, phash) VALUES (?, ?)", (url, phash))
    con.commit()
    con.close()