from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .model import Base

DATABASE_URL = "sqlite:///titanic.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def create_database():
    Base.metadata.create_all(engine)
