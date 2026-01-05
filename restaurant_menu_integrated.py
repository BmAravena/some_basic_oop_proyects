"""
Write a Python class called Restaurant or whichever ones you deem appropriate
Perform the following tasks:
Add items to the menu.
Reserve tables.
Take customer orders.
Print the menu.
Print the table reservations.
Print the customers’ orders.

"""

import random as ra


class Client():
    def __init__(self, name: str, phone: str):
        self.name = name
        self.phone = phone

    def get_information(self):
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}\n")
    
class Order():
    def __init__(self, client, table):
        self.client = client
        self.table = table
        self.order_menu = {}
        self.total = 0


    def add_food_menu(self, restaurant):
        print(f"Welcome {self.client.name}")
        restaurant.show_all_menu()

        while True:
            product_name = input("Choice the product: [nothing to exit]: ").capitalize()

            if product_name.lower() == 'nothing':
                break

            prize = restaurant.menu.get(product_name)

            if prize is None:
                print(f"{product_name} not available in our menu")
                continue

            self.order_menu[product_name] = prize

            self.total += prize

        print("Thanks for your preference, enjoy it")

    def get_total(self):
        return self.total
    
    def get_information(self):
        print(f"Client: {self.client.name}")
        print(f"Table num: {self.table.number}")
        print(f"Total: {self.total}")

    def show_menu(self):
        print(f"Client: {self.client.name}")
        for clave, valor in self.menu.items():
            print(clave, "=>", valor)
        print(f"Total: ${round(self.total, 2)}\n")


class Table():
    def __init__(self, number: int, client):
        self.number = number
        self.client = client

    def get_information(self):
        print(f"Table number: {self.number}")
        self.client.get_information()
        

class Restaurant():
    def __init__(self, name: str):
        self.name = name
        self.orders = []
        self.tables = [None] * 10
        self.menu = {
                    "Pizza": 10990.0,
                    "Hamburger": 8000.0,
                    "Soda": 1990.0,
                    "Beer": 4990.0 
                   } 

    def show_all_menu(self):
        for key, value in self.menu.items():
            print(key, "=>", value)


    def table_reservation(self):
        try:
            table_num_reserv = int(input("Put the table number to reserve: "))
            client_name = input("Put client name for the reservation: ")
            client_phone = input("Put client phone number: ")

            client_r = Client(client_name, client_phone)
            reserved_table = Table(table_num_reserv, client_r)

            if self.tables[table_num_reserv] is None:
                self.tables[table_num_reserv] = reserved_table
                print("Reservation successfully completed")

        
        except IndexError:
            print("The table doesn't exist.")

        except ValueError:
            print(f"Error, num cannot be an String")


    def take_order(self):
        try:
            table_number = int(input("Put the table number to the order: "))
            table_reserved = self.tables[table_number]
            if table_reserved is None:
                print(f"The table {table_number} is not reserved yet")

            else:
                client_name = input("Put client name for verify the reservation: ")
                if table_reserved.client.name == client_name:
                    client_r = Client(table_reserved.client.name, table_reserved.client.phone)
                    table_r = Table(table_number, client_r)

                    new_order = Order(client_r, table_r)
                    new_order.add_food_menu(self)
                    self.orders.append(new_order)

                    print("Order successfully placed")

                else:
                    print(f"Error cannot do the order, becausa table its reserved for {table_reserved.client.name}")

        except ValueError:
            print(f"Error, num cannot be an String")


    def show_menu_orders(self):
        for ord_menu in self.orders:
            ord_menu.show_menu()


    def show_table_reservation(self):
        reserved = [t for t in self.tables if t is not None]
        if not reserved:
            print(f"Error, Not tables reservations yet")
        else:
            for tab in self.tables:
                if tab is not None:
                    tab.get_information()
        

    def show_orders(self):
        if not self.orders:
            print(f"Error, Not orders yet")
        else:
            for ord in self.orders:
                ord.get_information()


    def add_product(self):
        try:
            product_name = input('Put the new product name: ').capitalize()
            if product_name in self.menu:
                print(f"Product {product_name} already exists.")

            else:
                prize = float(input(f"Put the {product_name} prize: "))
                self.menu[product_name] = prize
                print(f"Product {product_name} added successfully")

        except ValueError:
            print(f"Error, the prize must be float.")


    def menu_options(self):
        print(f"\nWelcome to {self.name} Restorant")
        print("[1] Add product to menu")
        print("[2] Table reservation")
        print("[3] Take order")
        print("[4] Show menu")
        print("[5] Show table reservations")
        print("[6] Show orders")
        print("[0] Exit")
 


    def main(self):
        while True:
            self.menu_options()
            option = input("Please choice an option[1-4]: ")
            match option:
                case '1':
                    self.add_product()
                case '2':
                    self.table_reservation()
                case '3':
                    self.take_order()
                case '4':
                    self.show_all_menu()
                case '5':
                    self.show_table_reservation()
                case '6':
                    self.show_orders()
                case '0':
                    print("Good bye, see you soon.")
                    break
                case _:
                    print("Invalid option, please try again.")
      


restaurant_1 = Restaurant("WRLD")
restaurant_1.main()