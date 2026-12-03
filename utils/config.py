import os
import sys

from dotenv import load_dotenv
from rich import print

load_dotenv()

TOKEN: str = str(os.getenv("TOKEN"))
if TOKEN == "None" or TOKEN == "":
    print("[red][b]Токена бота нет, пожалуйста, проверьте .env[/b][/red]")
    sys.exit(1)

try:
    API_ID: int = int(os.getenv("API_ID"))  # ty: ignore[invalid-argument-type]
    if API_ID == 0:
        raise TypeError
except TypeError:
    print("[red][b]Api_id нет, пожалуйста, проверьте .env[/b][/red]")
    sys.exit(1)

API_HASH: str = str(os.getenv("API_HASH"))
if API_HASH == "None" or API_HASH == "":
    print("[red][b]Api_hash нет, пожалуйста, проверьте .env[/b][/red]")
    sys.exit(1)

DB_URL = "sqlite+aiosqlite:///groups_settings.db"
