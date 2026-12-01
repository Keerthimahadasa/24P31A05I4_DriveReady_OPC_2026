# 👕 Clothing Store AI Assistant – Day 4

## 📌 Project Overview

The Clothing Store AI Assistant is an AI-powered chatbot developed using Python, Groq API, and LangChain.

It acts as a virtual assistant for a clothing store, helping customers check product prices, calculate total costs, and place clothing orders.

The chatbot uses custom tools to perform specific tasks and integrates with Google Sheets to store customer order details. It also uses structured output to extract customer information from natural-language messages.

## ✨ Features

- **AI-Powered Assistant:** Uses Groq's language model to understand customer queries.
- **Product Price Checking:** Provides prices of available clothing products.
- **Total Price Calculation:** Calculates the total cost based on product price and quantity.
- **Structured Data Extraction:** Extracts customer name, product, quantity, size, and color.
- **Google Sheets Integration:** Stores customer orders in a Google Spreadsheet.
- **Custom Tools:** Uses LangChain tools to perform specific operations.
- **AI Agent:** Automatically selects suitable tools based on customer queries.
- **Conversation History:** Maintains previous messages during an interactive session.
- **Tool Selection Comparison:** Compares how different tool names and descriptions affect agent tool selection.
- **Order Confirmation:** The assistant is instructed to obtain customer confirmation before saving an order.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| Groq API | AI model access |
| GPT-OSS 120B | Language model |
| LangChain | Agent and tool management |
| Pydantic | Structured data validation |
| Google Sheets | Order storage |
| gspread | Google Sheets integration |

## 👕 Available Products and Prices

The chatbot uses the following predefined product information:

| Product | Price |
|---|---:|
| Shirt | ₹500 |
| Jeans | ₹1,200 |
| T-shirt | ₹400 |
| Jacket | ₹1,500 |

## ⚙️ Installation and Setup

### Step 1: Open Google Colab

Create a new notebook using [Google Colab](https://colab.research.google.com/).

### Step 2: Install Required Libraries

```python
%pip install -qU langchain langchain-groq pydantic gspread
```

### Step 3: Configure the Groq API Key

1. Generate an API key from the [Groq Console](https://console.groq.com/).
2. Open the Secrets section in Google Colab.
3. Add a secret named `Groqapi`.
4. Paste your Groq API key.
5. Enable notebook access.

### Step 4: Initialize the AI Model

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
```

### Step 5: Create Custom Tools

The project defines three main tools:

- `check_price()` – Finds the price of a clothing product.
- `calculate_total()` – Calculates the total cost.
- `log_order()` – Saves customer orders to Google Sheets.

### Step 6: Implement Structured Output

Pydantic's `BaseModel` and `Field` are used to define the `ClothingOrder` schema.

The chatbot extracts the following details:

- Customer name
- Product
- Quantity
- Size
- Color

### Step 7: Connect Google Sheets

The project uses Google authentication and the `gspread` library to connect to Google Sheets.

It creates or opens a spreadsheet named **Clothing Store Orders** and stores customer orders in it.

### Step 8: Create the AI Agent

LangChain's `create_agent()` function combines the language model, custom tools, and system instructions.

The agent decides which tool to use depending on the customer's request.

### Step 9: Run the Interactive Chatbot

The final interactive loop allows customers to ask questions continuously. Type `exit` to end the conversation.

## 💬 Sample Interactions

### 1. Checking Product Price

```text
Customer: What is the price of a shirt?

Assistant: The price of a shirt is Rs 500.
```

### 2. Calculating Total Price

```text
Customer: What is the total price of 3 shirts?

Assistant: The total price of 3 shirts is Rs 1500.
```

### 3. Placing an Order

```text
Customer: I am Ravi. I want 2 black shirts in XL size.

Assistant: Your order details are:
Name: Ravi
Product: Shirt
Quantity: 2
Size: XL
Color: Black

Would you like me to confirm and save this order?
```

*These are illustrative interactions. Actual responses may vary.*

## 📊 Google Sheets Integration

Customer orders are stored in a Google Spreadsheet named `Clothing Store Orders`.

The spreadsheet contains the following columns:

| Customer Name | Product | Quantity | Size | Color |
|---|---|---:|---|---|
| Ravi | Shirt | 2 | XL | Black |
| Priya | Jeans | 1 | M | Blue |

## 🔍 Tool Selection Experiment

The project includes an experiment to understand how tool names and descriptions influence AI agent behavior.

Two agents are created:

- **Normal Agent:** Uses the original `check_price` tool.
- **Modified Agent:** Uses a renamed tool called `tool1`.

The selected tools are extracted and compared to observe the agent's tool-selection behavior.

## 📂 Project Structure

```text
Clothing-Store-AI-Assistant/
│
├── Day4_task.ipynb
└── README.md
```

- `Day4_task.ipynb` – Contains the complete chatbot implementation, tools, structured output, Google Sheets integration, and interactive conversation.
- `README.md` – Project documentation.

## 🔒 Security and Notes

- Store the Groq API key securely using Google Colab Secrets.
- Never upload API keys or credentials to GitHub.
- Google account authentication is required to access Google Sheets.
- Orders should only be saved after customer confirmation.
- Product prices are maintained in the predefined Python dictionary.
- The chatbot should not invent product prices or unavailable information.

## 🚀 Future Enhancements

- Add more clothing categories and product details.
- Integrate product images and size charts.
- Add stock availability checking.
- Implement order cancellation and modification.
- Add customer order tracking.
- Develop a web-based chatbot interface.
- Integrate online payment functionality.
- Connect the chatbot to a product database.

## 🎯 Conclusion

The Clothing Store AI Assistant demonstrates how Large Language Models, LangChain agents, custom tools, and structured output can be combined to build an intelligent shopping assistant.

By integrating Google Sheets, the project also demonstrates how AI agents can perform practical tasks such as managing and storing customer orders. It provides a foundation for developing smarter automated shopping and customer-support systems.
