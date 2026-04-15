from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings

## connection to the database,
engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})

## a class that creates database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

## how SQLAlchemy knows which classes are database tables
class Base(DeclarativeBase):    
    pass