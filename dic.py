"""
Implement functions to:

Search for a product by ID.

Update stock.

Add a product.
Delete a product.
List only products that are in stock.
"""

inventary = [
  { "id": 1, "nombre": "Mouse", "stock": 10 },
  { "id": 2, "nombre": "Teclado", "stock": 0 },
  { "id": 3, "nombre": "Monitor", "stock": 5 }
]

# Just options
def options():
    print("1. Search for a product by ID")
    print("2. Update stock")
    print("3. Add a product")
    print("4. Delete a product")
    print("5. List only products that are in stock")
    print("6. Exit")


# Inputs
def input_option() -> str:
    option = input("select an opction(1-6)")
    return option

def input_id() -> int:
    try: 
        id = int(input("Enter the product ID: "))
        return id
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return input_id()

def input_stock() -> int:
    try:
        stock = int(input("Enter the product new stock"))
        return stock
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return input_stock()

# Main functions
def search_product_by_id():
    id = input_id()
    for product in inventary:
        if product["id"] == id:
            return product


def update_stock():
    id = input_id()
    for product in inventary:
        if product["id"] == id:
            new_stock = int(input("Enter the new stock value: "))
            product["stock"] = new_stock
            return product


def add_product():
    id = input_id()
    name = input("Enter the product name: ")
    stock = input_stock()
    new_product = {"id": id, "nombre": name, "stock": stock}
    inventary.append(new_product)
    return new_product


def main():
    options()
    option = input_option()

