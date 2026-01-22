import sqlite3

def connect():
    return sqlite3.connect('library.db')

def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            status TEXT,
            issued_to TEXT
        )
    ''')

    conn.commit()
    conn.close()
