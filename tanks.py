import csv
import sys
import sqlite3
from datetime import datetime
sys.stdout.reconfigure(encoding="utf-8")

def check_level(level):
    if level > 10:
        return "шектен асты!"
    elif level < 4:
        return "Төмен деңгей!"
    else:
        return "Қалыпты"
db = sqlite3.connect("tanks.db")
db.execute("CREATE TABLE IF NOT EXISTS levels (time TEXT, tank TEXT, level REAL, status TEXT)")
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
all_levels = []
report = open("report.txt", "w", encoding="utf-8")   # ЖАҢА: есеп файлын ашу

with open("tanks.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        tank = row["tank"]
        level = float(row["level"])
        all_levels.append(level)

        status = check_level(level)
        print(tank, level, status, file=report)
        db.execute("INSERT INTO levels VALUES (?, ?, ?, ?)", (now, tank, level, status))
print("Максимум:", max(all_levels), file=report)   # ЖАҢА
print("Минимум:", min(all_levels), file=report)    # ЖАҢА

report.close() 
db.commit()                   # ЖАҢА: файлды жабу
db.close()
print("Есеп дайын: report.txt")   # экранға тек осы шығады