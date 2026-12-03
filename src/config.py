
import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega o arquivo .env localizado na raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not TOKEN:
    raise ValueError("Token do Telegram não encontrado no .env.")

if not CHAT_ID:
    raise ValueError("Chat ID do Telegram não encontrado no .env.")
