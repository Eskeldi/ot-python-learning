import asyncio
import random
import sys
from asyncua import Server

sys.stdout.reconfigure(encoding="utf-8")

async def main():
    server = Server()
    await server.init()
    server.set_endpoint("opc.tcp://127.0.0.1:4850")      # сервердің адресі

    idx = await server.register_namespace("tank_sim")
    tanks = await server.nodes.objects.add_object(idx, "Tanks")   # "Tanks" папкасы

    tags = {}
    for name in ["RVS-1", "RVS-2", "RVS-3", "RVS-4"]:
        tags[name] = await tanks.add_variable(idx, name, 7.0)     # 4 тег жасау

    print("Сервер іске қосылды: opc.tcp://127.0.0.1:4840")
    async with server:
        while True:                                    # тоқтамайтын цикл, PLC сияқты
            for name in tags:
                await tags[name].write_value(round(random.uniform(2, 12), 1))
            await asyncio.sleep(2)                     # әр 2 секунд сайын жаңарту

asyncio.run(main())