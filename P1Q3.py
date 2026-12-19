import csv
import sqlite3
import sys
 
DB = "users.db"
path = sys.argv[1] if len(sys.argv) > 1 else "users.csv"
 
rows = []
skipped = 0
try:
    with open(path, newline="", encoding="utf-8-sig") as f:
        for n, row in enumerate(csv.DictReader(f), start=2):  # line 1 is the header
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower() 
            rows.append((name, email))
except FileNotFoundError:
    raise SystemExit(f"no such file: {path}")
 
con = sqlite3.connect(DB)
con.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE)")
before = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]

con.executemany("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", rows)
con.commit()
after = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]
inserted = after - before
 
print(f"\n{len(rows) + skipped} rows read")
print(f"  {inserted} inserted")
print(f"  {skipped} skipped, bad data")
print(f"  {len(rows) - inserted} duplicates ignored")
 
out = con.execute("SELECT name, email FROM users ORDER BY name").fetchall()
con.close()
 
print(f"\n{'NAME':<22} EMAIL")
print("-" * 52)
for name, email in out:
    print(f"{name:<22} {email}")
