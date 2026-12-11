from sqlmodel import create_engine, Session
from sqlalchemy import event
from dotenv import load_dotenv
from os import getenv

load_dotenv()
sqlite_url = getenv('DATABASE_URL')

# timeout = segundos que o SQLite espera antes de desistir com "database is locked" (padrão: 5)
connect_args = {"check_same_thread": False, "timeout": 30}
engine = create_engine(sqlite_url, echo=True, connect_args=connect_args)

@event.listens_for(engine, "connect")
def configurar_sqlite(dbapi_connection, connection_record):
    # WAL: leitores e escritores trabalham ao mesmo tempo
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.execute("PRAGMA synchronous=NORMAL")
    cursor.close()

def get_session():
    with Session(engine) as session:
        yield session
