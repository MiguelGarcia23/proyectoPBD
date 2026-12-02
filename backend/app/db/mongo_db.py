from pymongo import MongoClient
from pymongo.database import Database

from app.config import settings

class MongoManager:
    
    def __init__(self, uri: str, nombre_bd: str) -> None:
        self._uri = uri
        self._nombre_bd = nombre_bd
        self.client: MongoClient | None = None

    def conectar(self) -> None:
        self.client = MongoClient(self._uri, serverSelectionTimeoutMS=5000, tz_aware=True)
        self.client.admin.command("ping")

    def cerrar(self) -> None:
        if self.client is not None:
            self.client.close()
            self.client = None

    def get_db(self) -> Database:
        if self.client is None:
            raise RuntimeError("MongoDB no está conectado")
        return self.client[self._nombre_bd]

    def ping(self) -> bool:
        try:
            self.get_db().command("ping")
            return True
        except Exception:
            return False
            
# Instancia única que comparte toda la aplicación
mongo_manager = MongoManager(settings.mongo_uri, settings.mongo_db)