# Import the FastAPI class from the fastapi package
# FastAPI is the main tool we use to create our web application
from fastapi import FastAPI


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
