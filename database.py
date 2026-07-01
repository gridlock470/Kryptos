import sqlite3

def init_db():
    con = sqlite3.connect('database.db')
    cursor = con.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            service TEXT PRIMARY KEY,
            encrypted_password BLOB NOT NULL,
            salt BLOB NOT NULL
        )
    """)
    con.commit()
    con.close()

def info_store(service, encrypted_password, salt):
    con = sqlite3.connect('database.db')
    cursor = con.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO passwords (service, encrypted_password, salt)
        VALUES (?, ?, ?)
    """, (service, encrypted_password, salt))
    con.commit()
    con.close()

def info_get(service):
    con = sqlite3.connect('database.db')
    cursor = con.cursor()
    cursor.execute("""
        SELECT encrypted_password, salt
        FROM passwords
        WHERE service = ?
    """, (service,))
    result = cursor.fetchone()
    con.close()
    return result  