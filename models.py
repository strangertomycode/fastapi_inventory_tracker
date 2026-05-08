# BaseModel helps us create data models easily
#
# FastAPI uses these models to:
# - validate incoming data
# - convert data into Python objects
# - automatically generate API documentation
from pydantic import BaseModel


# Optional means:
# this value is not required
from typing import Optional


# Product schema
#
# Think of this as the "shape" of product data
#
# This is NOT the database table.
# It is mainly used for:
# - request body validation
# - response formatting
class Product(BaseModel):
    # Product ID
    #
    # Optional because users should not manually
    # enter IDs while creating products
    #
    # Database automatically generates IDs
    id: Optional[int] = None

    # Product name
    name: str

    # Product description
    description: str

    # Product price
    price: float

    # Available stock quantity
    quantity: int
