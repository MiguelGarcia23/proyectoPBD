from cassandra.cluster import Cluster, Session
from cassandra.query import PreparedStatement

from app.config import settings


class CassandraManager:
    """Gestiona la conexión con Cassandra (métricas de visitas y ventas)."""

    def __init__(self, hosts: list[str], keyspace: str, puerto: int = 9042) -> None:
        self._hosts = hosts
        self._keyspace = keyspace
        self._puerto = puerto
        self.cluster: Cluster | None = None
        self.session: Session | None = None
        # Sentencias ya preparadas, para no preparar dos veces la misma consulta
        self._preparadas: dict[str, PreparedStatement] = {}

    def conectar(self) -> None:
        self.cluster = Cluster(self._hosts, port=self._puerto)
        self.session = self.cluster.connect(self._keyspace)

    def cerrar(self) -> None:
        if self.cluster is not None:
            self.cluster.shutdown()
            self.cluster = None
            self.session = None
            self._preparadas.clear()

    def get_session(self) -> Session:
        if self.session is None:
            raise RuntimeError("Cassandra no está conectado")
        return self.session

    def preparada(self, cql: str) -> PreparedStatement:
        """Devuelve la sentencia preparada (se prepara una sola vez y se reutiliza)."""
        if cql not in self._preparadas:
            self._preparadas[cql] = self.get_session().prepare(cql)
        return self._preparadas[cql]

    def ping(self) -> bool:
        try:
            self.get_session().execute("SELECT release_version FROM system.local")
            return True
        except Exception:
            return False


# Instancia única que comparte toda la aplicación
cassandra_manager = CassandraManager(
    hosts=[h.strip() for h in settings.cassandra_hosts.split(",")],
    keyspace=settings.cassandra_keyspace,
)
