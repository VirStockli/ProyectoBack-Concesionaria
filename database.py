"""
Configuración de la conexión a PostgreSQL
"""
# -*- coding: utf-8 -*-

from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.pool import StaticPool
import os
from dotenv import load_dotenv
import sys

# Asegurar UTF-8
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Cargar variables de entorno
load_dotenv()

# Obtener URL de la base de datos desde .env
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:admin@localhost:5432/autos_db"
)

# Crear motor de base de datos
# connect_args y poolclass son para evitar problemas de conexión
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Mostrar SQL en consola (cambiar a False en producción)
    future=True
)


def create_db_and_tables():
    """
    Crea todas las tablas en la base de datos
    Debe llamarse al iniciar la aplicación
    """
    SQLModel.metadata.create_all(engine)


def get_session():
    """
    Generador de sesiones para inyección de dependencias
    Proporciona una sesión de base de datos a cada request
    """
    with Session(engine) as session:
        yield session