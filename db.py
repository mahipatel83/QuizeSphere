


import sqlite3

def get_db_connection():
    return sqlite3.connect("users.db")

def get_db_connection1():
    return sqlite3.connect("logout_users.db")    

def create_table():

    # -------- users.db --------
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


    # -------- logout_users.db --------
    conn1 = get_db_connection1()
    cursor1 = conn1.cursor()

    cursor1.execute("""
        CREATE TABLE IF NOT EXISTS logout_users (
            id INTEGER,
            username TEXT,
            password TEXT
        )
    """)

    conn1.commit()
    conn1.close()