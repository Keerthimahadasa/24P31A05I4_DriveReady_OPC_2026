# 🍰 Sweet Crumbs Home Bakery – Order Management System

## 📌 Project Overview

Sweet Crumbs Home Bakery is a Python-based order management system that automates the bakery order approval process using **LangGraph** and **Pydantic**.

The system receives customer cake orders, validates the order details, requests human approval, and either saves or rejects the order.

This project demonstrates a four-node workflow with human-in-the-loop approval.

## 🎯 Project Objectives

- Create a structured workflow for bakery orders.
- Separate customer interaction from order management.
- Validate customer order details using Pydantic.
- Implement human approval using LangGraph.
- Save approved orders in a JSONL file.
- Understand duplicate records caused by incorrect workflow execution.

## 👥 Project Roles

### 1. Customer Assistant
Communicates with customers, understands their requirements, and collects cake order details.

### 2. Order Manager
Receives order information, validates it, requests human approval, and saves or rejects the order.

## 🛠️ Technologies Used

- **Python 3.15** – Programming language.
- **LangGraph** – Builds and manages the workflow.
- **Pydantic** – Validates structured order information.
- **Python-dotenv** – Manages environment variables.
- **JSONL** – Stores approved orders.
- **Git & GitHub** – Version control and project hosting.

## 📂 Project Structure

```text
SweetCrumbs_Order_System/
│
├── .venv/              # Virtual environment
├── main.py             # Main application
├── .env                # Environment variables
├── .gitignore          # Files excluded from GitHub
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── orders.jsonl        # Saved customer orders
```

## 🔄 Workflow Architecture

The project consists of four main nodes:

1. **Receive Order:** Receives customer information and validates it using Pydantic.
2. **Approval:** Pauses the workflow and requests human approval.
3. **Save Order:** Saves the order if it is approved.
4. **Reject Order:** Rejects the order if it is not approved.

### Workflow Diagram

```text
             START
               |
               v
         Receive Order
               |
               v
            Approval
               |
         +-----+-----+
         |           |
        YES          NO
         |           |
         v           v
     Save Order  Reject Order
         |           |
         v           v
        END         END
```

## 📦 Pydantic Data Model

The `OrderHandoff` model transfers structured information between the Customer Assistant and Order Manager.

It contains the following fields:

- Customer name
- Cake name
- Quantity
- Eggless preference
- Delivery date
- Optional customer phone number

Pydantic validates the order information and ensures that the quantity is greater than zero.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SweetCrumbs-Order-System.git
cd SweetCrumbs-Order-System
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python main.py
```

## 🧪 Testing

The application tests two approval paths.

### YES Path – Order Approved

- The order is received and validated.
- Human approval is requested.
- The order is approved.
- The order is saved in `orders.jsonl`.
- Final status: **Approved and Saved**.

### NO Path – Order Rejected

- The order is received and validated.
- Human approval is requested.
- The order is rejected.
- The order is not saved.
- Final status: **Rejected**.

## ⚠️ Deliberate Failure Experiment

To understand the importance of workflow execution order, the `save_order()` operation is deliberately moved before `interrupt()` in the approval node.

### Observation

When an order is approved:

1. The order is saved before the interruption.
2. The workflow pauses for human approval.
3. After approval, LangGraph resumes the interrupted node from its beginning.
4. The save operation executes again.
5. Two records are written into `orders.jsonl`.

### Result

**One approval produces two saved records instead of one.**

### Explanation

LangGraph restarts the interrupted node when it resumes. Therefore, operations performed before `interrupt()` may execute again.

This causes a duplicate side effect.

### Solution

The `save_order()` operation must be executed only after the approval decision. Restoring the original workflow ensures that an approved order is saved only once.

## 🔐 Security

- `.env` is excluded from GitHub using `.gitignore`.
- `.venv/` is excluded from GitHub.
- API keys and sensitive information should never be uploaded to a public repository.

## ✅ Conclusion

The Sweet Crumbs Home Bakery Order Management System demonstrates how LangGraph can organize a business process into separate workflow nodes and how Pydantic can validate information passed between roles.

It also highlights the importance of human approval and the risk of duplicate operations when an interrupted workflow resumes.

---

**Project:** Sweet Crumbs Home Bakery – Order Management System  
**Language:** Python  
**Framework:** LangGraph  
**Validation:** Pydantic
