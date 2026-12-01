from neo4j import Driver, GraphDatabase

from app.config import settings


class Neo4jManager:
    """Gestiona la conexión con Neo4j (relaciones y recomendaciones)."""

    def __init__(self, uri: str, usuario: str, password: str) -> None:
        self._uri = uri
        self._auth = (usuario, password)
        self.driver: Driver | None = None

    def conectar(self) -> None:
        self.driver = GraphDatabase.driver(self._uri, auth=self._auth)
        self.driver.verify_connectivity()

    def cerrar(self) -> None:
        if self.driver is not None:
            self.driver.close()
            self.driver = None

    def get_driver(self) -> Driver:
        if self.driver is None:
            raise RuntimeError("Neo4j no está conectado")
        return self.driver

    def ping(self) -> bool:
        try:
            self.get_driver().execute_query("RETURN 1")
            return True
        except Exception:
            return False


# Instancia única que comparte toda la aplicación
neo4j_manager = Neo4jManager(settings.neo4j_uri, settings.neo4j_user, settings.neo4j_password)