# Create a Product class
# A class is like a blueprint/template
# It tells Python what a Product should look like
class Product:
    # This variable belongs to the class itself
    # It keeps track of the next available ID
    #
    # First product will get ID = 1
    # Second product will get ID = 2
    # and so on...
    next_id = 1

    # __init__ runs automatically whenever we create a new Product
    #
    # Example:
    # Product("Laptop", "Gaming laptop", 75000, 5)
    #
    # The values passed go into:
    # name, description, price, quantity
    def __init__(self, name: str, description: str, price: float, quantity: int):

        # Automatically give the product an ID
        #
        # Example:
        # If next_id is 1,
        # this product gets id = 1
        self.id = Product.next_id

        # Increase next_id by 1
        #
        # So the next product gets the next number
        Product.next_id += 1

        # Save the product name
        self.name = name

        # Save the product description
        self.description = description

        # Save the product price
        self.price = price

        # Save the available quantity
        self.quantity = quantity
