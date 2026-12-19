import sqlite3
import requests 

url = "https://openlibrary.org/search.json"
db = "books.db"

try:
    r = requests.get(url, params={"q": "Cybersecurity", "limit": 20}, timeout=10)
    r.raise_for_status()
except requests.RequestException as e:
    raise SystemExit(f"Could not reach the API: {e}")

books = []
for d in r.json()["docs"]:
    title = d.get("title")
    if not title:
        continue

    authors = d.get("author_name")
    author = authors[0] if authors else None

    books.append((title, author, d.get("first_publish_year")))

print(f"fetched {len(books)} books")

con = sqlite3.connect(db)
con.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT, year INTEGER, UNIQUE(title, author))")
before = con.execute("SELECT COUNT(*) FROM books").fetchone()[0]
con.executemany("INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)", books)
con.commit()
after = con.execute("SELECT COUNT(*) FROM books").fetchone()[0]
print(f"inserted {after - before} new rows")
rows = con.execute("SELECT title, author, year FROM books ORDER BY year IS NULL, year").fetchall()
con.close()

print(f"\n{'TITLE':<45} {'AUTHOR':<24} YEAR")
print("-" * 76)
for title, author, year in rows:
    print(f"{title[:44]:<45} {(author or '-')[:23]:<24} {year or '-'}")
print(f"\n{len(rows)} books in {db}")



