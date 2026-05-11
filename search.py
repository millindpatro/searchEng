import sqlite3
from collections import defaultdict


def search(query):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    scores = defaultdict(int)

    for word in query.split():
        c.execute("SELECT page_id FROM words WHERE word=?", (word.lower(),))
        results = c.fetchall()

        for (page_id,) in results:
            scores[page_id] += 1

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    output = []
    for page_id, score in ranked:
        c.execute("SELECT url FROM pages WHERE id=?", (page_id,))
        url = c.fetchone()[0]
        output.append((url, score))

    conn.close()
    return output