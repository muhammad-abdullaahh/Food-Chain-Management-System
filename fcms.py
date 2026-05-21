import abc

class Observer(abc.ABC):
    @abc.abstractmethod
    def update(self, message: str) -> None:
        pass

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

class User(Observer):
    def __init__(self, name, role, permissions):
        self.name = name
        self.role = role
        self.permissions = permissions
        self.notifications = []

    def update(self, message):
        self.notifications.append(message)

class UserFactory:
    @staticmethod
    def create_user(role, name):
        role_clean = role.strip().lower().replace(" ", "")
        if role_clean in ["restaurantmanager", "manager"]:
            return User(name, "Restaurant Manager", ["Monitor Orders", "View Reports", "Manage Users"])
        elif role_clean == "chef":
            return User(name, "Chef", ["View Orders", "Prepare Food"])
        elif role_clean in ["deliverystaff", "delivery", "rider"]:
            return User(name, "Delivery Staff", ["View Deliveries", "Update Delivery Status"])
        elif role_clean == "customer":
            return User(name, "Customer", ["Place Order", "Track Order"])
        else:
            raise ValueError("Invalid role provided.")

class Order:
    def __init__(self, order_id, customer_name, items):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = items
        self.status = "Placed"

class FCMSModel:
    def __init__(self):
        self.users = []
        self.orders = []
        self.notifier = Subject()
        self.order_id_counter = 1000

    def register_user(self, role, name):
        user = UserFactory.create_user(role, name)
        self.users.append(user)
        self.notifier.attach(user)
        return user

    def create_order(self, customer_name, items):
        self.order_id_counter += 1
        order = Order(self.order_id_counter, customer_name, items)
        self.orders.append(order)
        self.notifier.notify(f"New Order #{order.order_id} placed by {customer_name} for {', '.join(items)}.")
        return order

    def update_order_status(self, order_id, status):
        for order in self.orders:
            if order.order_id == order_id:
                order.status = status
                self.notifier.notify(f"Order #{order_id} status updated to {status}.")
                return order
        return None

class FCMSView:
    @staticmethod
    def print_menu():
        print("\n=== FOOD CHAIN MANAGEMENT SYSTEM ===")
        print("1. Register a New User")
        print("2. Display Registered Users and Permissions")
        print("3. Place a New Food Order")
        print("4. Update Order Status")
        print("5. View All Orders and Notification Logs")
        print("6. Run System Simulation")
        print("0. Exit")
        print("====================================")

    @staticmethod
    def display_users(users):
        print("\n--- Registered Users ---")
        if not users:
            print("No users registered.")
            return
        for u in users:
            print(f"Name: {u.name} | Role: {u.role} | Permissions: {', '.join(u.permissions)}")

    @staticmethod
    def display_orders(orders):
        print("\n--- Orders Summary ---")
        if not orders:
            print("No orders available.")
            return
        for o in orders:
            print(f"Order #{o.order_id} | Customer: {o.customer_name} | Items: {', '.join(o.items)} | Status: {o.status}")

    @staticmethod
    def display_notifications(users):
        print("\n--- Notification Log (User Inboxes) ---")
        for u in users:
            print(f"{u.role} {u.name} Inbox:")
            if not u.notifications:
                print("  No new messages.")
            for n in u.notifications:
                print(f"  - {n}")

class FCMSController:
    def __init__(self):
        self.model = FCMSModel()
        self._seed_default_data()

    def _seed_default_data(self):
        self.model.register_user("Restaurant Manager", "Zubair")
        self.model.register_user("Chef", "Sajid")
        self.model.register_user("Delivery Staff", "Tariq")
        self.model.register_user("Customer", "Kamran")

    def run(self):
        while True:
            FCMSView.print_menu()
            choice = input("Enter choice (0-6): ").strip()
            if choice == "1":
                role = input("Enter role (Manager/Chef/Delivery/Customer): ").strip()
                name = input("Enter name: ").strip()
                try:
                    user = self.model.register_user(role, name)
                    print(f"User {user.name} successfully registered.")
                except ValueError as e:
                    print(f"Error: {e}")
            elif choice == "2":
                FCMSView.display_users(self.model.users)
            elif choice == "3":
                name = input("Enter customer name: ").strip()
                items_input = input("Enter items (comma-separated): ").strip()
                items = [i.strip() for i in items_input.split(",") if i.strip()]
                if items:
                    self.model.create_order(name, items)
                    print("Order placed.")
                else:
                    print("Invalid input.")
            elif choice == "4":
                try:
                    order_id = int(input("Enter Order ID: ").strip())
                    status = input("Enter new status (Preparing/Prepared/Delivered): ").strip()
                    order = self.model.update_order_status(order_id, status)
                    if order:
                        print("Order status updated.")
                    else:
                        print("Order not found.")
                except ValueError:
                    print("Invalid Order ID.")
            elif choice == "5":
                FCMSView.display_orders(self.model.orders)
                FCMSView.display_notifications(self.model.users)
            elif choice == "6":
                self.run_simulation()
            elif choice == "0":
                print("Exiting application.")
                break
            else:
                print("Invalid option. Try again.")

    def run_simulation(self):
        print("\n--- Automated Simulation ---")
        order = self.model.create_order("Kamran", ["Burger", "Fries"])
        self.model.update_order_status(order.order_id, "Preparing")
        self.model.update_order_status(order.order_id, "Prepared")
        self.model.update_order_status(order.order_id, "Delivered")
        FCMSView.display_orders(self.model.orders)
        FCMSView.display_notifications(self.model.users)
        print("--- Simulation Complete ---")

if __name__ == "__main__":
    app = FCMSController()
    app.run()
