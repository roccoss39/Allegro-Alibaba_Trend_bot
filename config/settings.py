import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    CLIENT_ID = os.getenv("ALLEGRO_CLIENT_ID")
    CLIENT_SECRET = os.getenv("ALLEGRO_CLIENT_SECRET")
    API_BASE_URL = os.getenv("ALLEGRO_API_BASE_URL")
    AUTH_URL = os.getenv("ALLEGRO_AUTH_URL")

    @classmethod
    def validate(cls):
        if not all([cls.CLIENT_ID, cls.CLIENT_SECRET, cls.API_BASE_URL, cls.AUTH_URL]):
            raise ValueError("Brak kompletnej konfiguracji w pliku .env!")

settings = Settings()