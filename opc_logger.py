import asyncio
import sqlite3
import sys
from datetime import datetime
from asyncua import Client

sys.stdout.reconfigure(encoding="utf-8")

TANKS = ["RVS-1", "RVS-2", "RVS-3", "RVS-4"]


def check_level(level):                        # 2-циклдегі функция
    if level > 10:
        return "шектен асты!"
    elif level < 4:
        return "Төмен деңгей!"
    else:
        return "Қалыпты"


async def main():
    db = sqlite3.connect("tanks.db")           # 2-циклдегі дерекқор
    db.execute("CREATE TABLE IF NOT EXISTS levels (time TEXT, tank TEXT, level REAL, status TEXT)")

    async with Client("opc.tcp://127.0.0.1:4850") as client:   # 3-циклдегі клиент
        idx = await client.get_namespace_index("tank_sim")

        for i in range(5):                     # 5 рет оқу
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("---", now, "---")

            for name in TANKS:                 # әр танк үшін
                tag = await client.nodes.objects.get_child([f"{idx}:Tanks", f"{idx}:{name}"])
                level = await tag.read_value()
                status = check_level(level)
                print(name, level, status)
                db.execute("INSERT INTO levels VALUES (?, ?, ?, ?)", (now, name, level, status))

            db.commit()
            await asyncio.sleep(2)             # 2 секунд күту

    db.close()
    print("Дайын: 5 рет оқылды, tanks.db-ге жазылды")


asyncio.run(main())