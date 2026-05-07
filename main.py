# Import the FastAPI class from the fastapi package
# FastAPI is the main tool we use to create our web application
from fastapi import FastAPI

# Import the Product class from models.py
# We will use this class to create product objects
from models import Product

# Create an instance (object) of the FastAPI application
# Think of this as creating the actual app/server
app = FastAPI()


# @app.get("/") is called a "route"
# It tells FastAPI:
# "When someone visits the homepage (/) using a GET request,
# run the function below."
#
# "/" means the root/home page of the website
#
# GET request = asking the server for information
@app.get("/")

# This function will run when the homepage is visited
# Function name can be anything, here it is hello_world
def hello_world():

    # Whatever we return gets sent back to the user/browser
    # Here we are returning simple text
    return "Hello World!"


# Create a list to store all products
# Think of this like a small temporary database
products = [
    # First product
    Product(name="Laptop", description="Gaming laptop", price=75000, quantity=5),
    # Second product
    Product(name="Mouse", description="Wireless mouse", price=1200, quantity=20),
]


# Create an API route
# When someone visits /products using a GET request,
# this function will run
@app.get("/products")

# Function to return all products
def get_all_products():

    # Send the products list back to the user
    return products


# Create a GET route
#
# {id} means:
# FastAPI expects a value in the URL
#
# Example:
# /product/1
# /product/2
#
# Whatever number is written in the URL
# will go into the 'id' parameter
@app.get("/product/{id}")

# Function to get a single product using its ID
def get_product_by_id(id: int):

    # Loop through all products one by one
    for product in products:
        # Check if current product's ID
        # matches the ID from the URL
        if product.id == id:
            # If found, return that product
            return product

    # If loop finishes and no product is found,
    # return this message
    return "Product not found!"
