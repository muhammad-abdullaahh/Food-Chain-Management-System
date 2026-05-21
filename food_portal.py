class FoodChainPortal:
    def __init__(self):
        self.users = {}
        self.orders = {}
        self.subscribers = []
        self.order_counter = 1000
        self.seed_data()

    def create_user(self, role, name):
        role_clean = role.strip().lower()
        if role_clean == "manager":
            permissions = ["Monitor Orders", "Generate Reports"]
        elif role_clean == "chef":
            permissions = ["Cook Food", "Kitchen Control"]
        elif role_clean == "rider":
            permissions = ["Deliver Food", "Map Access"]
        elif role_clean == "customer":
            permissions = ["Place Orders", "Track Food"]
        else:
            raise ValueError("Role not recognized")
        
        user_info = {
            "name": name,
            "role": role.title(),
            "permissions": permissions,
            "inbox": []
        }
        self.users[name] = user_info
        self.subscribers.append(name)
        return user_info

    def register_observer(self, name):
        if name not in self.subscribers:
            self.subscribers.append(name)

    def remove_observer(self, name):
        if name in self.subscribers:
            self.subscribers.remove(name)

    def dispatch_notification(self, text):
        for name in self.subscribers:
            if name in self.users:
                self.users[name]["inbox"].append(text)

    def submit_order(self, customer, dishes):
        self.order_counter += 1
        order_id = self.order_counter
        self.orders[order_id] = {
            "id": order_id,
            "customer": customer,
            "items": dishes,
            "status": "Placed"
        }
        self.dispatch_notification(f"Alert: Order #{order_id} placed by {customer} for {', '.join(dishes)}.")
        return order_id

    def transition_order(self, order_id, next_status):
        if order_id in self.orders:
            self.orders[order_id]["status"] = next_status
            self.dispatch_notification(f"Alert: Order #{order_id} is now {next_status}.")
            return True
        return False

    def render_menu(self):
        print("\n--- RESTAURANT PORTAL ---")
        print("1. Add New User")
        print("2. List Users & Permissions")
        print("3. Add New Order")
        print("4. Edit Order Status")
        print("5. View Order Report & Alerts")
        print("6. Execute Demo Run")
        print("0. Quit Portal")
        print("-------------------------")

    def display_users(self):
        print("\n--- User List ---")
        for name, info in self.users.items():
            print(f"{name} ({info['role']}) - Permissions: {', '.join(info['permissions'])}")

    def display_orders(self):
        print("\n--- Orders List ---")
        for o_id, detail in self.orders.items():
            print(f"Order #{o_id} | Customer: {detail['customer']} | Items: {', '.join(detail['items'])} | Status: {detail['status']}")

    def display_inboxes(self):
        print("\n--- Users Mailbox Alerts ---")
        for name, info in self.users.items():
            print(f"Mailbox for {info['role']} {name}:")
            if not info["inbox"]:
                print("  No new alerts.")
            for alert in info["inbox"]:
                print(f"  - {alert}")

    def seed_data(self):
        self.create_user("manager", "Kamran")
        self.create_user("chef", "Hamza")
        self.create_user("rider", "Bilal")
        self.create_user("customer", "Asad")

    def run_portal(self):
        while True:
            self.render_menu()
            choice = input("Option: ").strip()
            if choice == "1":
                r = input("Role (manager/chef/rider/customer): ").strip()
                n = input("Name: ").strip()
                try:
                    self.create_user(r, n)
                    print(f"User {n} created.")
                except ValueError as e:
                    print(f"Error: {e}")
            elif choice == "2":
                self.display_users()
            elif choice == "3":
                cust = input("Customer name: ").strip()
                items_str = input("Dishes (comma separated): ").strip()
                dishes = [d.strip() for d in items_str.split(",") if d.strip()]
                if dishes:
                    self.submit_order(cust, dishes)
                    print("Order received.")
                else:
                    print("Dishes list cannot be empty.")
            elif choice == "4":
                try:
                    o_id = int(input("Order ID: ").strip())
                    stat = input("New status: ").strip()
                    if self.transition_order(o_id, stat):
                        print("Order status updated.")
                    else:
                        print("Order not found.")
                except ValueError:
                    print("Invalid input.")
            elif choice == "5":
                self.display_orders()
                self.display_inboxes()
            elif choice == "6":
                self.run_demo()
            elif choice == "0":
                print("Exiting.")
                break
            else:
                print("Try again.")

    def run_demo(self):
        print("\n--- Start Demo Run ---")
        oid = self.submit_order("Asad", ["Chicken Karahi", "Naan"])
        self.transition_order(oid, "Preparing")
        self.transition_order(oid, "Ready")
        self.transition_order(oid, "Delivered")
        self.display_orders()
        self.display_inboxes()
        print("--- Demo Finished ---")

if __name__ == "__main__":
    portal = FoodChainPortal()
    portal.run_portal()
