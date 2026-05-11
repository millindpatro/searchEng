import sqlite3
conn = sqlite3.connect("database.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS pages (
 id INTEGER PRIMARY KEY,
 url TEXT UNIQUE,
 content TEXT
)
""")
c.execute("""
CREATE TABLE IF NOT EXISTS words (
 word TEXT,
 page_id INTEGER
)
""")
conn.commit()
conn.close()
