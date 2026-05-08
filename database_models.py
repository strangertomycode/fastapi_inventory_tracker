# declarative_base:
# used to create database models (tables)
from sqlalchemy.orm import declarative_base

# Column and data types for table fields
from sqlalchemy import Column, Integer, String, Float


# Base class for all database models
#
# Every table model will inherit from this
Base = declarative_base()


# Product table model
#
# This class represents the "products" table
# inside PostgreSQL
class Product(Base):
    # Actual table name in database
    __tablename__ = "products"

    # Product ID
    #
    # primary_key=True:
    # makes this the unique identifier
    #
    # index=True:
    # makes searching faster
    #
    # autoincrement=True:
    # database automatically generates IDs
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # Product name
    #
    # nullable=False means:
    # this field cannot be empty
    name = Column(String, nullable=False)

    # Product description
    description = Column(String, nullable=False)

    # Product price
    price = Column(Float, nullable=False)

    # Available stock quantity
    quantity = Column(Integer, nullable=False)
