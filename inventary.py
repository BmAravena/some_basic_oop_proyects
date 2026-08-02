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
    option = input("select an opction(1-6): ")
    return option

def input_id() -> int:
    while True:
        try:
            return int(input("Enter the product ID: "))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def input_stock() -> int:
    while True:
        try:
            return int(input("Enter the product new stock: "))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

# Main functions
def search_product_by_id() -> None:
    id = input_id()
    for product in inventary:
        if product["id"] == id:
            print(f"Product found: {product}")

    print(f"Product with ID {id} not found.")


# Return True if products ID already exits, otherwise return False
def search_product_bool(id: int) -> bool:
    for product in inventary:
        if product["id"] == id:
            return True
    return False


def update_stock() -> None:
    id = input_id()
    for product in inventary:
        if product["id"] == id:
            new_stock = int(input("Enter the new stock value: "))
            product["stock"] = input_stock()
            print(f"Stock updated for product ID {id}: {product}")


def add_product() -> None:
    id = input_id()
    if search_product_bool(id):
        print(f"Product with ID {id} already exists. Try again with other ID")
        return
    
    name = input("Enter the product name: ")
    stock = input_stock()
    new_product = {"id": id, "nombre": name, "stock": stock}
    inventary.append(new_product)
    print(f"Product added: {new_product}")
    

def delete_product_by_id() -> None:
    id = input_id()
    for i, product in enumerate(inventary):
        if product["id"] == id:
            del inventary[i]
            print(f"Product with ID {id} has been deleted.")

 
def list_products_in_stock() -> None:
    products_in_stock = [product for product in inventary if product["stock"] > 0]
    print("Products in stock:")
    for product in products_in_stock:
        print(f" - {product['nombre']} (ID: {product['id']}, Stock: {product['stock']})")


# Main
def main():
    while True:
        options()
        option = input_option()
        match option:
            case '1':
                search_product_by_id()
            case '2':
                update_stock()
            case '3':
                add_product()
            case '4':
                delete_product_by_id()
            case '5':
                list_products_in_stock()
            case '6':
                print("Exiting the program.")
                break
            case _:
                print("Invalid option, please try again.")

            
# Call main function
if __name__ == "__main__":
    main()

