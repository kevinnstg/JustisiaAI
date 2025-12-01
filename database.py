import sqlite3
import datetime

DB_NAME = 'justisia.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Table for Search Logs
    c.execute('''CREATE TABLE IF NOT EXISTS search_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    kronologi TEXT,
                    predicted_pasal TEXT,
                    confidence REAL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
    
    # Table for Dictionary (Optional, can be pre-populated)
    c.execute('''CREATE TABLE IF NOT EXISTS dictionary (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    term TEXT UNIQUE,
                    definition TEXT
                )''')
    
    # Seed some dictionary terms if empty
    c.execute("SELECT count(*) FROM dictionary")
    if c.fetchone()[0] == 0:
        terms = [
            ('Terdakwa', 'Orang yang dituntut, diperiksa, dan diadili di sidang pengadilan.'),
            ('Penggugat', 'Orang yang mengajukan gugatan perkara perdata.'),
            ('Tergugat', 'Orang yang ditarik ke muka pengadilan karena ia digugat.'),
            ('Saksi', 'Orang yang memberikan keterangan guna kepentingan penyidikan, penuntutan, dan peradilan.'),
            ('Pasal', 'Bagian dari undang-undang yang berisi aturan hukum tertentu.')
        ]
        c.executemany("INSERT INTO dictionary (term, definition) VALUES (?, ?)", terms)
    
    conn.commit()
    conn.close()

def log_search(kronologi, predicted_pasal, confidence):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO search_logs (kronologi, predicted_pasal, confidence) VALUES (?, ?, ?)",
              (kronologi, predicted_pasal, confidence))
    conn.commit()
    conn.close()

def get_dictionary_term(term):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT definition FROM dictionary WHERE term LIKE ?", (f"%{term}%",))
    result = c.fetchone()
    conn.close()
    return result[0] if result else None

def get_all_dictionary():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT term, definition FROM dictionary")
    results = c.fetchall()
    conn.close()
    return results

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
