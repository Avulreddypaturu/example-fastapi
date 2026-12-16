from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .config import settings

SQLALCHEMY_DATABASE_URL = URL.create(
	drivername="postgresql+psycopg2",
	username=settings.database_username,
	password=settings.database_password,
	host=settings.database_hostname,
	port=int(settings.database_port),
	database=settings.database_name,
)
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()

# while True:
#     try:
#         conn = psycopg2.connect(host='localhost', database='postgres', user='postgres', password='postgres',cursor_factory=RealDictCursor)
#         cursor = conn.cursor()
#         print("Database connection was successful!")
#         break
#     except psycopg2.Error as error:
#         print(f"Database connection failed: {error}")
#         time.sleep(3)
#     print("error", error)


