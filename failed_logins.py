import csv
import sys

sys.stdout.reconfigure(encoding="utf-8")

LIMIT = 3          # осыдан көп сәтсіз әрекет болса — күдікті

by_ip = {}         # бос сөздік: {IP: әрекет саны}
by_user = {}

with open("real_logins.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        ip = row["ip"]
        if ip in by_ip:
            by_ip[ip] = by_ip[ip] + 1
        else:
            by_ip[ip] = 1
        user = row["user"]
        if user in by_user:
                    by_user[user] = by_user[user] + 1
        else:
                    by_user[user] = 1
print("Сәтсіз кіру әрекеттері (IP бойынша):")
for ip, count in by_ip.items():
    print("Қазір тексеріліп жатыр:", ip)
    if count > LIMIT:
        print(ip, count, "← КҮДІКТІ!")
    else:
        print(ip, count)
for user, count in by_user.items():
    if count > LIMIT:
        print(user, count, "← КҮДІКТІ!")
    else:
        print(user, count)