import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")

db = sqlite3.connect("tanks.db")

rows = db.execute("SELECT time, level, status FROM levels WHERE tank = ?", ("RVS-2",))

for row in rows:
    print(row)

db.close()