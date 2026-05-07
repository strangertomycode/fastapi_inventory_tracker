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
    # Create the first product object
    Product("Laptop", "Gaming laptop", 75000, 5),
    # Create the second product object
    Product("Mouse", "Wireless mouse", 1200, 20),
]


# Create an API route
# When someone visits /products using a GET request,
# this function will run
@app.get("/products")

# Function to return all products
def get_all_products():

    # Send the products list back to the user
    return products
