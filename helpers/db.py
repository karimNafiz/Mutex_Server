import sqlite3



def create_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS bots(
            id  INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            status INTEGER NOT NULL,
            location TEXT NOT NULL
        )
    ''')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT,
            sent_time TEXT,
            bot_id INTEGER NOT NULL,
            FOREIGN KEY (bot_id) REFERENCES bots(id) ON DELETE CASCADE
        )
    ''')


    conn.commit()
    conn.close()

def query_db(query, params=()):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute(query, params)
    conn.commit()

    conn.close()



def fetch_db(query, params=()):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute(query, params)
    result = cur.fetchall()

    conn.close()
    return result

