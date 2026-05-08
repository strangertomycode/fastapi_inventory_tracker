# create_engine:
# creates connection between Python and database
#
# sessionmaker:
# helps us create database sessions
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


# Database connection URL
#
# Format:
# database_type://username:password@host/database_name
db_url = "postgresql://postgres:password@localhost/inventory-tracker"


# Create database engine
#
# Engine is responsible for talking to PostgreSQL
engine = create_engine(db_url)


# Create session factory
#
# A session is used to:
# - read data
# - insert data
# - update data
# - delete data
#
# autoflush=False:
# prevents automatic database updates before commit
#
# bind=engine:
# connects sessions to our database engine
session = sessionmaker(autoflush=False, bind=engine)
