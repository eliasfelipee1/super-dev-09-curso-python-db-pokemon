import os
from pathlib import Path

from dotenv import load_dotenv

RAIZ_PROJETO = Path(__file__).resolve().parents[1]

# este arquivo fica em src/settings/settings.py: um nivel acima e a raiz (src)
# RAIZ_PROJETO é uma constante (padrao SCREAMING_SNAKE_CASE)
load_dotenv(RAIZ_PROJETO / ".env")



class Settings:
    def __init__(self):
        self.db_host: str = os.getenv("DB_HOST")
        self.db_port: int = os.getenv("DB_PORT")
        self.db_user: str = os.getenv("DB_USER")
        self.db_password: str = os.getenv("DB_PASS")
        self.db_name: str = os.getenv("DB_NAME")

        self.app_host: str = os.getenv("APP_HOST")
        self.app_port: str = os.getenv("APP_PORT")



configuracoes = Settings()

#print(configuracoes.app_host)
# py src\settings\settings.py
