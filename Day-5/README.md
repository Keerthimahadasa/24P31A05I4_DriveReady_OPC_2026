# 🍰 Sweet Crumbs – AI-Powered Home Bakery Chatbot

## 📌 Project Overview

Sweet Crumbs is an AI-powered chatbot designed for a home bakery. It helps customers get information about bakery products, prices, delivery policies, payment methods, and opening hours.

The chatbot uses **Groq LLM, LangChain, and Retrieval-Augmented Generation (RAG)** to provide accurate answers from bakery-specific information. It also supports order validation, Google Sheets integration, and conversation memory.

## 🎯 Objectives

- Provide quick and friendly responses to customer queries.
- Display bakery product prices and availability information.
- Answer frequently asked questions using a knowledge base.
- Collect and validate customer order details.
- Store confirmed customer orders in Google Sheets.
- Maintain separate conversation histories for different users.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| LangChain | Building the AI agent |
| Groq API | Accessing the language model |
| GPT-OSS-20B | Language model |
| ChromaDB | Vector database for FAQ storage |
| RAG | Retrieving relevant bakery information |
| Pydantic | Order data validation |
| Google Sheets | Storing customer orders |
| gspread | Connecting Python with Google Sheets |
| Pandas | Handling test data and CSV reports |

## ✨ Features

### 1. AI-Powered Customer Support
- Answers customer questions in a friendly and conversational manner.
- Provides information about bakery products and services.
- Handles different types of customer queries.

### 2. Product Price Checking
- Retrieves prices from the bakery menu.
- Calculates the total price based on product quantity.

### 3. RAG-Based FAQ System
- Stores bakery FAQs in ChromaDB.
- Retrieves relevant information based on customer questions.
- Provides answers about delivery, payments, cancellations, storage, allergens, and other bakery policies.

### 4. Order Management
- Collects customer name, product, quantity, pickup date, and eggless preference.
- Validates order information using Pydantic.
- Calculates the total order amount.
- Saves confirmed orders to Google Sheets.

### 5. Conversation Memory
- Maintains conversation history using LangChain's InMemorySaver.
- Uses thread IDs to maintain separate conversations.
- Prevents one customer's conversation history from mixing with another's.

### 6. Tool Calling and Agent Inspection
- Uses LangChain tools to retrieve prices, check opening hours, search FAQs, and log orders.
- Inspects the tools selected by the AI agent for different questions.

### 7. Testing
- Tests the chatbot using predefined questions.
- Checks whether answers match expected results.
- Tests unknown questions, memory isolation, and order validation.
- Generates a CSV test report.

## 🧁 Bakery Menu

| Product | Price |
|---|---:|
| Chocolate Cake | ₹500 |
| Vanilla Cake | ₹400 |
| Plum Cake | ₹600 |
| Red Velvet Cake | ₹700 |
| Black Forest Cake | ₹600 |
| Cupcake | ₹80 |
| Brownie | ₹100 |

## ⚙️ Project Workflow

1. The customer enters a question or order request.
2. The LangChain agent processes the message using the Groq language model.
3. The agent selects the appropriate tool when required.
4. For FAQ questions, relevant information is retrieved from ChromaDB.
5. For price questions, the menu tool calculates the price.
6. For orders, Pydantic validates the customer details.
7. After customer confirmation, the order is saved to Google Sheets.
8. Conversation memory maintains the context of the interaction.

## 🚀 How to Run the Project

This project is designed to run in **Google Colab**.

### Step 1: Open Google Colab
Create a new notebook in Google Colab.

### Step 2: Install Dependencies

```python
%pip install -qU langchain langchain-groq pydantic gspread chromadb pandas
```

### Step 3: Configure Groq API Key

1. Create or obtain a Groq API key.
2. Open the Secrets section in Google Colab.
3. Add a secret named `Groqapi`.
4. Paste your API key as its value.
5. Enable notebook access to the secret.

### Step 4: Configure Google Sheets

1. Create a Google Spreadsheet named `Sweet Crumbs Orders`.
2. Add the required columns:

```text
name, item, qty, date, eggless, total
```

3. Authenticate your Google account in Colab.
4. Give the authenticated account access to the spreadsheet.

### Step 5: Run the Notebook

Execute the notebook cells in order, from dependency installation to the final interactive chatbot.

### Step 6: Start Chatting

Enter customer questions or order requests in the interactive chat section.

Type `exit` to stop the chatbot or `new` to start a new conversation thread.

## 🧪 Testing

The project includes test cases for:

- Delivery charges
- UPI and cash payment methods
- Photo cake preparation time
- Regular order preparation time
- Free candles
- Plum cake ingredients
- Product prices
- Multiple product quantities
- Bakery opening hours
- Unknown questions
- Conversation memory isolation
- Invalid order quantities
- Google Sheets order logging

The test results are also exported as a CSV report.

## 📁 Project Structure

```text
Sweet-Crumbs-AI-Chatbot/
│
├── Day5.ipynb
│
├── test_results.csv
│
└── README.md
```

- `Day5.ipynb` – Main project notebook containing the chatbot implementation.
- `test_results.csv` – Generated test results.
- `README.md` – Project documentation.

## 🔮 Future Enhancements

- Add a graphical user interface for customers.
- Integrate online payment options.
- Add real-time order status tracking.
- Support multiple languages.
- Add product images and a visual bakery menu.
- Deploy the chatbot as a website or WhatsApp chatbot.
- Store conversation history permanently in a database.

## 👩‍💻 Conclusion

Sweet Crumbs demonstrates how AI agents, RAG, LangChain tools, and Google Sheets can be combined to build a practical bakery customer-support chatbot. It simplifies customer interactions, provides bakery-related information, and helps manage customer orders efficiently.

---

**Project:** Sweet Crumbs – AI-Powered Home Bakery Chatbot  
**Environment:** Google Colab  
**Language:** Python