import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import sqlite3


visited = set()

conn = sqlite3.connect("database.db")
c = conn.cursor()


def add_to_db(url, text):
    try:
        c.execute("INSERT OR IGNORE INTO pages (url, content) VALUES (?, ?)", (url, text))
        conn.commit()

        c.execute("SELECT id FROM pages WHERE url=?", (url,))
        page_id = c.fetchone()[0]

        for word in text.split():
            c.execute("INSERT INTO words (word, page_id) VALUES (?, ?)", (word.lower(), page_id))

        conn.commit()
    except:
        pass

def crawl(url, depth=2):
    if depth == 0 or url in visited:
        return

    try:
        res = requests.get(url, timeout=5)
        soup = BeautifulSoup(res.text, "html.parser")

        visited.add(url)
        print("Crawled:", url)

        text = soup.get_text()
        add_to_db(url, text)

        for link in soup.find_all("a", href=True):
            next_url = urljoin(url, link["href"])
            crawl(next_url, depth - 1)

    except Exception as e:
        print("Error:", e)

crawl("https://apple.com", depth=2)