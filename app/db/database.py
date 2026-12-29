#SQLAlchemy como ORM
#SessionLocal para manejo de sesiones
#Base para modelos
#Engine para conexion a BD
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

#Cadena de conexion
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

#Creacion del motor
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

#Creacion de la sesion
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Creacion de la base de datos
class Base(DeclarativeBase): 
    pass

def get_db():
    with SessionLocal() as db:
        yield db