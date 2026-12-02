
# 🍰 Sweet Crumbs Home Bakery
### AI-Powered Bakery Order Management System

## 📌 Project Overview

Sweet Crumbs Home Bakery is an AI-powered bakery order management system built using Python, LangChain, and LangGraph.

The project uses multiple AI agents to manage customer interactions, answer bakery-related questions, handle cake orders, create promotional posts, and process orders with owner approval.

A supervisor agent coordinates the different agents and ensures that each request is handled by the appropriate team member.

The main goal is to simplify bakery operations by automating customer support, order management, and marketing activities.

---

## ✨ Features

### 1. Customer Support
- Responds to customer greetings and queries.
- Provides information about bakery products.
- Answers questions about delivery, payment, cancellation, and other policies.
- Provides bakery opening hours.

### 2. Sales and Order Management
- Accepts cake orders from customers.
- Collects customer name, cake type, quantity, delivery date, and eggless preference.
- Checks product prices.
- Calculates the total order amount.
- Supports different cake varieties.

### 3. Owner Approval System
- Sends completed orders for owner approval.
- Allows the owner to approve or reject an order.
- Processes only approved orders.

### 4. Order Processing
- Saves approved orders in a CSV file.
- Generates an order invoice.
- Maintains order records for future reference.

### 5. Marketing Support
- Allows the owner to request promotional content.
- Generates social media posts and promotional messages using AI.

### 6. FAQ Management
- Uses ChromaDB for storing bakery-related frequently asked questions.
- Retrieves relevant information based on customer queries.

### 7. Logging
- Records application activities and errors.
- Stores logs in `team.log` for debugging.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Building AI agents and integrating language models |
| LangGraph | Managing agent workflows and communication |
| Groq API | Provides access to the LLM |
| ChromaDB | Vector database for FAQ retrieval |
| Pydantic | Data validation and structured outputs |
| CSV | Storing customer orders |
| python-dotenv | Managing environment variables |

---

## 🤖 AI Agent Architecture

The system consists of a supervisor and multiple specialized agents.

### Supervisor Agent
- Receives customer or owner messages.
- Determines which agent should handle the request.
- Coordinates the workflow.
- Finishes the process after the task is completed.

### Sales Agent
- Handles customer queries.
- Provides product and bakery information.
- Collects order details.
- Calculates order totals.

### Marketing Agent
- Creates promotional content.
- Generates social media posts and offers.

### Owner Approval Agent
- Requests the owner's permission before processing an order.
- Handles approval or rejection.

### Operations Agent
- Processes approved orders.
- Saves order information.
- Generates invoices.

### Decline Agent
- Handles rejected orders.
- Informs the customer that the order was not accepted.

---

## 📂 Project Structure

```text
SweetCrumbs_Order_System/
│
├── app.py
├── team.py
├── agents.py
├── tools.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   ├── orders.csv
│   └── chroma/
│
├── team.log
│
└── .venv/
```

### File Description

| File | Description |
|---|---|
| `app.py` | Main application entry point |
| `team.py` | Defines the LangGraph workflow and supervisor |
| `agents.py` | Contains the specialized AI agents |
| `tools.py` | Contains bakery tools, menu, prices, FAQs, and order-saving functions |
| `requirements.txt` | Lists required Python packages |
| `.env` | Stores the Groq API key |
| `data/orders.csv` | Stores approved customer orders |
| `data/chroma/` | Stores the FAQ vector database |
| `team.log` | Stores application logs |
| `.gitignore` | Specifies files Git should ignore |

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd SweetCrumbs_Order_System
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API Key

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

### Step 6: Run the Application

```bash
python app.py
```

---

## 💬 Example Usage

### Customer Interaction

**Customer:**
```text
Good morning
```

**Bot:**
```text
Good morning! How can I help you today?
```

### Price Inquiry

**Customer:**
```text
What is the price of plum cake?
```

**Bot:**
```text
The price of plum cake is Rs 500.
```

### Delivery Inquiry

**Customer:**
```text
Do you deliver to my area?
```

**Bot:**
```text
We deliver within 5 km of the bakery.
Delivery charges are Rs 50.
```

### Cake Order

**Customer:**
```text
I'm Ravi, book 2 eggless plum cakes for 24 December.
```

The system collects the order details and calculates the total.

**Owner Approval:**
```text
Customer: Ravi
Item: 2 x plum cake
Date: 24 December
Total: Rs 1000

Enter yes / no:
```

After approval, the order is saved in the CSV file and an invoice is generated.

### Marketing Request

**Owner:**
```text
Owner: Create a Christmas promotion post.
```

The marketing agent generates promotional content for the bakery.

---

## 🔄 Workflow

1. The customer or owner enters a message.
2. The supervisor identifies the appropriate agent.
3. The selected agent processes the request.
4. If an order is completed, it is sent for owner approval.
5. Approved orders are processed and saved.
6. The system returns the final response.

---

## 🔐 Environment Variables and Security

- Store API keys in the `.env` file.
- Never upload API keys or passwords to GitHub.
- Add `.env` and `.venv/` to `.gitignore`.
- Keep customer order information protected.

---

## 🚀 Future Enhancements

- Develop a graphical user interface or web application.
- Integrate WhatsApp for customer communication.
- Add online payment integration.
- Provide real-time order tracking.
- Add customer order history.
- Generate PDF invoices.
- Add email and SMS notifications.
- Introduce an analytics dashboard for bakery sales.
- Add inventory and ingredient management.

---

## 🎯 Conclusion

Sweet Crumbs Home Bakery demonstrates how AI agents and workflow automation can simplify everyday bakery operations.

By combining LangChain, LangGraph, and Groq, the system provides an automated approach to customer support, order management, owner approvals, and marketing.

The project demonstrates the practical application of multi-agent AI systems in a small business environment.

---

## 👩‍💻 Project Information

**Project Name:** Sweet Crumbs Home Bakery

**Project Type:** AI-Based Order Management System

**Programming Language:** Python

**Core Frameworks:** LangChain and LangGraph

**LLM Provider:** Groq
