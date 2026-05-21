# 🍕 BiteFlow: Food Chain Management & Real-Time Event Portal

[![Language](https://img.shields.io/badge/language-Python%203-blue.svg)](https://www.python.org/)
[![Architecture](https://img.shields.io/badge/architecture-MVC%20%2F%20OOP-orange.svg)](#)
[![Design Patterns](https://img.shields.io/badge/patterns-Factory%20%7C%20Observer-brightgreen.svg)](#)

**BiteFlow** is a robust, modular, and event-driven command-line terminal portal designed for end-to-end food chain operations. By leveraging enterprise software engineering paradigms—such as **Factory Method**, **Observer**, and **Model-View-Controller (MVC)** architectural patterns—BiteFlow successfully decouples domain models, user interface rendering, and asynchronous-like state propagation to deliver an optimal command-line platform.

---

## ✨ Key Features

* **👥 Dynamic Role Factory**: Instantly provision system accounts (`Restaurant Manager`, `Chef`, `Delivery Staff`, and `Customer`) pre-seeded with custom granular permissions using a centralized Creational Factory.
* **🔔 Real-Time Event Dispatcher**: An elegant publish-subscribe (Observer) system that broadcasts order updates and kitchen statuses instantly to registered users' active notifications.
* **🏗️ Robust MVC Architecture**: Strict separation of concerns keeping underlying business rules separate from interactive CLI components for seamless portability (e.g., swapping console output for a Web/GUI frontend).
* **⚡ Dual-Engine CLI**: Includes both the core architectural MVC-backed portal (`fcms.py`) and a consolidated lightweight implementation (`food_portal.py`) to showcase different implementation approaches.
* **🤖 Automated Sandbox Simulation**: Run a complete order-to-delivery lifecycle simulation with a single click to see the design patterns and event propagation operating in real-time.

---

## 📐 Architecture & Design Patterns

BiteFlow is engineered around three primary architectural principles to ensure maintainability, scalability, and loose coupling.

```
       [ Client CLI Action ]
                 │
                 ▼
        ┌─────────────────┐
        │   Controller    │◀────────────────┐
        └─────────────────┘                 │
             │         │                    │ (Input updates)
             │         │                    │
  (Updates   │         │ (Invokes View      │
   State)    ▼         ▼  Rendering)        │
      ┌───────────┐   ┌───────────┐         │
      │   Model   │   │   View    │─────────┘
      └───────────┘   └───────────┘
            │
            ├─► UserFactory  ──► [Instantiates Concrete Roles]
            │
            └─► Subject      ──► [Notifies Registered Observers]
```

### 1. 👥 Factory Method Pattern (Creational)
* **Problem**: Statically defining different roles and mapping static lists of system permissions results in fragile, highly coupled client-side logic.
* **Solution**: Implemented `UserFactory.create_user()` to dynamically handle concrete object creation, role sanitization, and automated permission seeding based on the specified role.
* **Benefits**:
  * **Scalability**: Seamlessly add new corporate roles (e.g., `Inventory Staff`, `Financial Admin`) without modifying the controller or order workflow.
  * **Modularity**: Client modules only depend on the simplified interface rather than concrete constructors.

### 2. 🔔 Observer Pattern (Behavioral)
* **Problem**: Decoupling real-time kitchen updates, delivery dispatches, and customer status alerts from the core order state engine.
* **Solution**: Configured a `Subject` interface representing our event broker, alongside an `Observer` blueprint inherited by all system users.
* **Benefits**:
  * **Loose Coupling**: The state engine doesn't need to know the structure or quantity of active users. It simply publishes event strings to the broker.
  * **Extensibility**: Inboxes and real-time outputs can easily be wired to email, SMS, or Push Notification APIs in the future without breaking core workflow logic.

### 3. 🏗️ Model-View-Controller (MVC)
* **Problem**: UI styling edits frequently break underlying data schemas, or modifications to order formulas require rebuilding rendering scripts.
* **Solution**: Segmented the workspace into three independent layers:
  * **Model (`Order`, `FCMSModel`)**: Sole source of truth for application states, order metrics, and notification registries.
  * **View (`FCMSView`)**: Terminal GUI renderer that purely formats structures and formats screen outputs.
  * **Controller (`FCMSController`)**: Brain coordinating user commands, processing state transitions, and driving the View.

---

## 📂 Codebase Overview

The workspace consists of two main self-contained executable drivers:

* 📄 **`fcms.py`**: The flagship implementation containing the full architectural design system. Houses distinct class systems for Factory (`UserFactory`), Observer (`Subject`, `Observer`), Model (`FCMSModel`, `Order`), View (`FCMSView`), and Controller (`FCMSController`).
* 📄 **`food_portal.py`**: A consolidated, lightweight adaptation of the portal showcasing dynamic role-permission mappings and list-based observer subscription models inside a single interactive flow.

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.6+** installed on your system.

### Running the Flagship MVC Application
1. Open your terminal or Command Prompt in the repository root directory.
2. Run the main controller script:
   ```cmd
   python fcms.py
   ```
3. Use the menu choices (`1` through `5`) to interact manually, or press **`6`** to run the **Automated sandbox simulation**.

### Running the Consolidated Portal
1. Run the lightweight portal driver:
   ```cmd
   python food_portal.py
   ```
2. Interact using the standalone terminal options or run the quick demo via option **`6`**.

---

## 🤖 Sandbox Simulation Flow

Option **`6`** in the core CLI executes an automated walkthrough demonstrating end-to-end event propagation:

1. **Order Placed**: Customer `Kamran` submits an order for `["Burger", "Fries"]`.
2. **Broadcast Event**: System triggers an automated notification alert broadcasted immediately to all user mailboxes.
3. **State Transition (Preparing)**: The system updates status to `Preparing` -> `Subject` publishes notifications to staff.
4. **State Transition (Prepared)**: Kitchen finishes preparation; status updates to `Prepared`.
5. **State Transition (Delivered)**: Delivery staff drops off the package; status updates to `Delivered`.
6. **Telemetry & Log Output**: Views the final updated order registry alongside a comprehensive inbox dump showing all chronological events received by each user.
