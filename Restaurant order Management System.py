#Restaurant order Management System

class Restaurant():
    def __init__(self):
        self.menu={1:{"name":"Veg Briyani","price":180,"available":True},
                   2:{"name":"Chicken Briyani","price":300,"available":True},
                   3:{"name":"Veg Fired Rice","price":140,"available":True},
                   4:{"name":"Chicken Fired Rice","price":170,"available":True},
                   5:{"name":"Pizza","price":250,"available":True},
                   6:{"name":"Ice Cream","price":80,"available":True}}
        self.orders=[]
        self.order_id=1001

    #display Food Items
    def display_menu(self):
        print("\n--------- RESTUARANT MENU -------")
        for item_id,details in self.menu.items():
            if details["available"]:
                print(item_id,details["name"],
                    "RS.",details["price"])
            else:
                print(item_id,details["name"],"- Unavailable")    

class Admin(Restaurant):
    def __init__(self,restaurant):
        self.__dict__ = restaurant.__dict__

    #ADD FOOD
    def add_food(self):
        food_name = input("Enter the food name: ")
        price = int(input("Enter the food price: "))

        new_id = max(self.menu.keys(), default=0) + 1

        self.menu[new_id] = {
            "name": food_name,
            "price": price,
            "available": True
        }

        print("Food added successfully!")

    #UPDATE FOOD
    def update_food(self):

        food_id = int(input("Enter food ID: "))

        if food_id in self.menu:

            print("1. Update Food Name")
            print("2. Update Food Price")

            choice = input("Enter choice: ")

            if choice == "1":

                name = input("Enter new food name: ")
                self.menu[food_id]["name"] = name

                print("Food name updated successfully!")

            elif choice == "2":

                price = int(input("Enter new price: "))
                self.menu[food_id]["price"] = price

                print("Food price updated successfully!")

            else:
                print("Invalid choice!")

        else:
            print("Food ID not found!")

    def update_order_status(self):

        if not self.orders:
            print("No orders available!")
            return

        print("\n------- UPDATE ORDER STATUS -------")

        for order in self.orders:
            print("Order ID:", order["order_id"],
                "| Customer:", order["customer"],
                "| Status:", order["status"])

        order_id = input("\nEnter Order ID: ")

        selected_order = None

        for order in self.orders:
            if str(order["order_id"]) == order_id:
                selected_order = order
                break

        if selected_order is None:
            print("Order ID not found!")
            return

        print("\n1. Pending")
        print("2. Preparing")
        print("3. Ready")
        print("4. Delivered")

        choice = input("Select new status: ")

        status_options = {
            "1": "Pending",
            "2": "Preparing",
            "3": "Ready",
            "4": "Delivered"
        }

        if choice in status_options:
            selected_order["status"] = status_options[choice]
            print("Order status updated successfully!")
        else:
            print("Invalid choice!")



    def view_orders(self):

        if not self.orders:
            print("No orders available!")
            return

        print("\n========== ALL CUSTOMER ORDERS ==========")

        for order in self.orders:

            print("\nOrder ID:", order["order_id"])
            print("Customer:", order["customer"])
            print("Status:", order["status"])

            print("\nOrdered Items:")

            for item in order["items"]:
                print(
                    item["food"],
                    "| Quantity:", item["quantity"],
                    "| Amount: Rs.", item["amount"]
                )

            print("Total Amount: Rs.", order["total"])
            print("----------------------------------")

    #DELETE FOOD
    def delete_food(self):

        food_ids = input("Enter food IDs to delete: ").split(",")

        for item in food_ids:

            try:
                food_id = int(item.strip())

                if food_id in self.menu:

                    deleted_item = self.menu.pop(food_id)

                    print(deleted_item["name"], "deleted successfully!")

                else:
                    print("Food ID not found!")

            except ValueError:
                print("Please enter valid numeric Food IDs!")

        print("\nUpdated Menu:")
        self.display_menu()

    #UPDATE AVAILABILITY
    def update_availability(self):

        food_id = int(input("Enter food ID: "))

        if food_id in self.menu:

            print("1. Available")
            print("2. Out of Stock")

            choice = input("Select availability: ")

            if choice == "1":

                self.menu[food_id]["available"] = True
                print("Food is now Available!")

            elif choice == "2":

                self.menu[food_id]["available"] = False
                print("Food is now Out of Stock!")

            else:
                print("Invalid choice!")

        else:
            print("Food ID not found!")

    def admin_menu(self):
        while True:
            print("\n===== ADMIN MENU =====")
            print("1. Display Menu")
            print("2. Add Food")
            print("3. Update Food Availability")
            print("4. Update Order Status")
            print("5. View Orders")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.display_menu()

            elif choice == "2":
                self.add_food()

            elif choice == "3":
                self.update_availability()

            elif choice == "4":
                self.update_order_status()

            elif choice == "5":
                self.view_orders()

            elif choice == "6":
                break

            else:
                print("Invalid choice!")
    

class Customer(Restaurant):
    def __init__(self,restaurant):
        self.__dict__ = restaurant.__dict__

    #take order
    def take_order(self):

        customer_name = input("Enter customer name: ")

        self.cart = []

        while True:

            self.display_menu()

            choice = int(input("\nEnter food ID (0 to finish): "))

            if choice == 0:
                break

            if choice in self.menu:

                food = self.menu[choice]

                if not food["available"]:
                    print("Sorry! Food is out of stock.")
                    continue

                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Invalid quantity!")
                    continue

                amount = food["price"] * quantity

                self.cart.append({
                    "food": food["name"],
                    "price": food["price"],
                    "quantity": quantity,
                    "amount": amount
                })

                print("Item added to cart!")

            else:
                print("Invalid food ID!")

        if not self.cart:
            print("No items ordered.")
            return

        total = sum(item["amount"] for item in self.cart)

        order = {
            "order_id": self.order_id,
            "customer": customer_name,
            "items": self.cart.copy(),
            "total": total,
            "status": "Pending"
        }

        self.orders.append(order)
        self.order_id += 1

        print("Order placed successfully!")
        print("Total amount: Rs.", total)

    #ADD VIEW CART
    def view_cart(self):

        if not self.cart:
            print("Your cart is empty!")
            return

        total = 0

        print("\n------- YOUR CART -------")

        for item in self.cart:

            print(item["food"],
                "Quantity:", item["quantity"],
                "Amount:", item["amount"])

            total += item["amount"]

        print("Total Amount: Rs.", total)

    #REMOVE ORDER ITEM 
    def remove_order_item(self):

        if not self.cart:
            print("Your cart is empty!")
            return

        for i, item in enumerate(self.cart, start=1):
            print(i, item["food"])

        choice = int(input("Enter item number to remove: "))

        if 1 <= choice <= len(self.cart):

            removed = self.cart.pop(choice - 1)

            print(removed["food"], "removed successfully!")

        else:
            print("Invalid item number!")  

    #Generate _bill
    def generate_bill(self):
        if not self.orders:
            print("No orders available!")
            return
    
        order=self.orders[-1]
    
        print("\n========= CUSTOMER BILL =========")
    
        print("Order ID:", order["order_id"])
        print("Customer:", order["customer"])
    
        print("--------------------------------")
    
        for item in order["items"]:
            print(item["food"],
                item["quantity"],
                "x",
                item["price"],
                "=",
                item["amount"])
    
        print("---------------------------------")
        print("Total Amount: Rs.",order["total"]) 


    def customer_menu(self):
        while True:
            print("\n===== CUSTOMER MENU =====")
            print("1. Display Menu")
            print("2. Take Order")
            print("3. View Cart")
            print("4. Remove Order Item")
            print("5. Generate Bill")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.display_menu()

            elif choice == "2":
                self.take_order()

            elif choice == "3":
                self.view_cart()

            elif choice == "4":
                self.remove_order_item()

            elif choice == "5":
                self.generate_bill()    

            elif choice == "6":
                break

            else:
                print("Invalid choice!")

def main():
    restaurant = Restaurant()

    admin = Admin(restaurant)
    customer = Customer(restaurant)

    while True:
        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. Admin")
        print("2. Customer")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            admin.admin_menu()
            continue

        elif choice == "2":
            customer.customer_menu()
            continue

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()