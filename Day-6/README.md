# Day 6 – AI Chatbots Using LangGraph

## Project Overview

This project demonstrates the development of two AI-powered chatbots using **LangGraph, LangChain, and Groq LLM**.

The chatbots understand user messages, identify their intent, and generate appropriate responses based on the user's queries.

The project contains two chatbots:

1. **Bakery Chatbot** – Helps customers with cake orders, bakery FAQs, pricing, delivery information, and order management.
2. **Clothing Store Chatbot** – Assists customers with clothing-related questions, product information, and order enquiries.

## Technologies Used

- **Python** – Programming language
- **LangChain** – Framework for building LLM-powered applications
- **LangGraph** – Manages chatbot workflows using graphs
- **Groq API** – Provides access to large language models
- **Google Colab** – Development and execution environment
- **Google Sheets** – Stores bakery order information (Bakery Chatbot)

## Features

### 1. Bakery Chatbot

- Identifies customer intent as Order, FAQ, or Other.
- Answers questions about bakery products and services.
- Provides information about cake prices, delivery, and opening hours.
- Collects customer details for cake orders.
- Supports order logging using Google Sheets.
- Handles greetings and unrelated messages.

### 2. Clothing Store Chatbot

- Identifies customer intent from messages.
- Answers frequently asked questions about clothing.
- Handles product and order-related enquiries.
- Provides responses based on the chatbot's instructions.
- Handles greetings and other general messages.

## How It Works

Both chatbots follow an intent-based workflow:

1. **User Input:** The customer sends a message.
2. **Intent Classification:** The LLM identifies the purpose of the message.
3. **Routing:** LangGraph directs the message to the appropriate node.
4. **Response Generation:** The chatbot generates a relevant response.
5. **Output:** The response is displayed to the customer.

## Workflow Architecture

```text
             Customer Message
                    |
                    v
            Intent Classification
                    |
                    v
              LangGraph Router
                    |
          +---------+---------+
          |         |         |
          v         v         v
         FAQ       Order     Other
          |         |         |
          v         v         v
       Response  Process    General
                 Order     Response
          |         |         |
          +---------+---------+
                    |
                    v
              Final Response
```

## Installation and Setup

### Step 1: Install Dependencies

```python
!pip install -qU langchain langchain-core langchain-groq langgraph chromadb gspread
```

### Step 2: Configure Groq API Key

- Create a Groq API key.
- Add it to Google Colab Secrets.
- Use the secret name `Groqapi`.
- Access the key securely in your notebook.

### Step 3: Configure Google Sheets

For the Bakery Chatbot:

- Authenticate your Google account.
- Create or connect a Google Spreadsheet.
- Use the spreadsheet to store customer order details.

### Step 4: Run the Notebook

Execute the code cells in the correct order in Google Colab and test the chatbots using different customer messages.

## Sample Test Messages

### Bakery Chatbot

- "Do you deliver to my area?"
- "I'm Ravi, book 2 eggless plum cakes for 24 Dec."
- "Good morning!"
- "Is the plum cake nut-free?"

### Clothing Store Chatbot

Use clothing-related questions, product enquiries, order requests, and greetings to test the chatbot's responses.

## Learning Outcomes

- Understanding LangChain and LangGraph.
- Building AI chatbots using Large Language Models.
- Implementing intent classification.
- Creating conditional workflows using StateGraph.
- Connecting LLMs with external tools.
- Integrating Google Sheets for order management.
- Understanding how AI agents process customer requests.

## Conclusion

This project demonstrates how LangGraph can be used to build structured, intent-based AI chatbots. By combining LLMs, conditional routing, and external integrations, the chatbots can handle different customer interactions in an organized and efficient way.