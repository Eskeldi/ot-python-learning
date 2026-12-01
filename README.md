# OT Python Learning

Learning projects that combine industrial automation (OT/ICS) with Python and cybersecurity.
Built by an automation engineer (АСУ ТП) as part of a self-study plan.
All data in this repository is test data. No real plant data is included.

## Projects

| Script | What it does |
|---|---|
| `tanks.py` | Reads tank levels from CSV, checks HI/LO alarm limits, writes a report and stores history in SQLite |
| `read_db.py` | Reads the level history of one tank from the SQLite database |
| `opc_server.py` | Simple OPC UA server that simulates 4 tank level tags |
| `opc_client.py` | OPC UA client that reads tag values from the server |
| `opc_logger.py` | Full chain: OPC UA server → Python → alarm logic → SQLite archive |
| `failed_logins.py` | Counts failed Windows logon attempts (Event ID 4625) per IP and per user, flags suspicious activity |

## Skills

- Python: files, CSV, functions, dictionaries, SQLite, asyncio
- OPC UA (asyncua library)
- Security basics: Purdue model, ISA/IEC 62443 zones and conduits, Windows event logs
- CISA ICS training: 210W-1, 210W-2

## Қазақша

Өнеркәсіптік автоматтандыру (АСУ ТП), Python және киберқауіпсіздікті біріктіретін оқу жобалары.
Барлық деректер тест деректері, нақты кәсіпорын деректері жоқ.
