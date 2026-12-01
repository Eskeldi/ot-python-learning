import asyncio
from asyncua import Client

async def main():
    async with Client("opc.tcp://127.0.0.1:4850") as client:
        idx = await client.get_namespace_index("tank_sim")
        for name in ["RVS-1", "RVS-2", "RVS-3", "RVS-4"]:
            tag = await client.nodes.objects.get_child([f"{idx}:Tanks", f"{idx}:{name}"])
            print(name, await tag.read_value())

asyncio.run(main())