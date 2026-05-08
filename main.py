# FastAPI helps us create APIs very easily
from fastapi import FastAPI, Depends

# Pydantic model (used for request/response validation)
from models import Product

# Database session and engine
from database import session, engine

# SQLAlchemy database models
import database_models

# Used for database dependency injection
from sqlalchemy.orm import Session


# Create FastAPI app
app = FastAPI()


# Create database tables automatically
#
# If the table already exists,
# SQLAlchemy will not create it again
database_models.Base.metadata.create_all(bind=engine)


# Simple homepage route
@app.get("/")
def hello_world():
    return "Hello World!"


# Database dependency
#
# This function:
# - opens a database session
# - gives it to the route
# - closes it automatically after request finishes
def get_db():

    db = session()

    try:
        yield db

    finally:
        db.close()


# GET ALL PRODUCTS
#
# Fetches all products from database
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):

    # SELECT * FROM products
    db_products = db.query(database_models.Product).all()

    return db_products


# GET SINGLE PRODUCT
#
# Example:
# /product/1
@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):

    # Find first product whose ID matches
    db_product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == id)
        .first()
    )

    if db_product:
        return db_product

    return "Product not found!"


# CREATE PRODUCT
#
# POST is used to add new data
@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):

    # Convert Pydantic model into SQLAlchemy model
    db_product = database_models.Product(**product.model_dump())

    # Add product into database
    db.add(db_product)

    # Save changes
    db.commit()

    # Refresh gets updated data from DB
    #
    # Important because database automatically
    # generates the ID
    db.refresh(db_product)

    return db_product


# UPDATE PRODUCT
#
# PUT is usually used for updating data
@app.put("/product/{id}")
def update_product(
    id: int,
    product: Product,
    db: Session = Depends(get_db),
):

    # Find product by ID
    db_product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == id)
        .first()
    )

    # If product exists, update fields
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity

        # Save updated data
        db.commit()

        return "Product updated successfully"

    return "Product not found"


# DELETE PRODUCT
#
# DELETE removes data from database
@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):

    # Find product by ID
    db_product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == id)
        .first()
    )

    # Delete product if found
    if db_product:
        db.delete(db_product)

        # Save changes
        db.commit()

        return "Product deleted"

    return "Product not found"
