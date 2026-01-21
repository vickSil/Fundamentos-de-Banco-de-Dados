from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

# Engine de conexão com o PostgreSQL
engine = create_engine(
    "postgresql+psycopg2://postgres:1234@localhost:5432/sistema_academico"
)

# Base declarativa do ORM
Base = declarative_base()
