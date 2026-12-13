from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database = "sqlite:///./tracker.db"

engine = create_engine(database, connect_args={"check_same_thread": False})  #Creates database

sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #Used to create a database connection through an API
base = declarative_base() # Partner class the table will use

