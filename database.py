from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base #sessionmaker -> each session lets you to talk to the database | declarative_base -> base class for your ORM models.
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False)

Base = declarative_base()