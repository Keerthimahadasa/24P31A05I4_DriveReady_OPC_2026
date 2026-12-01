# 🍰 Sweet Crumbs Home Bakery – AI Chatbot

## 📌 Project Overview

Sweet Crumbs Home Bakery is an AI-powered chatbot designed to answer customer queries about a home bakery. It uses the Groq API and LangChain to provide polite and helpful responses to customers.

The chatbot can answer questions about placing orders, eggless cake availability, and other bakery-related queries based on the information provided in its system prompt.

## ✨ Features

- **AI-Powered Responses:** Uses Groq's language model to generate responses.
- **Order Information:** Answers customer questions about ordering.
- **Eggless Cake Information:** Informs customers that eggless cake options are available.
- **Order Notice:** Provides information that orders require 24 hours' notice.
- **Polite Communication:** Responds politely in fewer than 60 words.
- **Interactive Chat:** Allows users to ask multiple questions continuously.
- **Exit Option:** Users can type `exit` to end the conversation.

## 🛠️ Technologies Used

- Python
- Google Colab
- LangChain
- Groq API
- `langchain-groq`
- Groq model: `openai/gpt-oss-120b`

## ⚙️ Installation and Setup

### Step 1: Open Google Colab

Create a new notebook in [Google Colab](https://colab.research.google.com/).

### Step 2: Install the Required Library

Run the following command:

```python
!pip install -q langchain-groq
```

### Step 3: Configure the Groq API Key

1. Generate an API key from the [Groq Console](https://console.groq.com/).
2. Open the Secrets section in Google Colab.
3. Add a new secret with the name `Grokapi`.
4. Paste your Groq API key as its value.
5. Enable notebook access for the secret.

### Step 4: Import Libraries

```python
from langchain_groq import ChatGroq
import os
from google.colab import userdata
```

### Step 5: Set the API Key

```python
os.environ["GROQ_API_KEY"] = userdata.get("Grokapi")
```

### Step 6: Initialize the Language Model

```python
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
```

### Step 7: Define the Chatbot Instructions

The chatbot is configured with a system prompt that defines its role, bakery information, and response rules.

### Step 8: Run the Chatbot

Define the `ask()` function to send customer questions to the language model and receive responses.

Run the interactive loop to start chatting with the bakery assistant.

## 💬 Sample Questions

- How can I order?
- Do you provide eggless cakes?
- How much advance notice is required for an order?

## 🖥️ Sample Interaction

```text
You: Do you provide eggless cakes?

Chatbot: Yes! We offer eggless versions
of all our cakes.

You: How much advance notice is required?

Chatbot: Please place your order at least
24 hours in advance.

You: exit

Chatbot: Thank you! Visit again.
```

## 📂 Project Structure

```text
Sweet-Crumbs-Chatbot/
│
└── README.md
```

The Python chatbot code is currently executed in Google Colab.

## 🔒 Security

- The Groq API key is stored securely using Google Colab Secrets.
- API keys should never be shared publicly or uploaded to GitHub.
- The chatbot follows predefined instructions to avoid providing unsupported bakery information.

## 🚀 Future Enhancements

- Add bakery menu and price details.
- Integrate order placement functionality.
- Add customer contact and order tracking features.
- Develop a web-based chatbot interface.
- Store customer orders in a database.

## 👩‍💻 Conclusion

The Sweet Crumbs Home Bakery chatbot demonstrates how AI and large language models can be used to automate customer communication. It provides quick, polite, and informative responses while making bakery-related information easier for customers to access.
