# Import BaseModel from pydantic
# BaseModel helps us create data models easily
from pydantic import BaseModel

# Optional means:
# this value is not required
from typing import Optional


# Create a Product model
# Think of this as a blueprint for products
class Product(BaseModel):
    # Product ID
    # Optional because we do not want users
    # to manually enter it
    id: Optional[int] = None

    # Product name
    name: str

    # Product description
    description: str

    # Product price
    price: float

    # Available stock quantity
    quantity: int
