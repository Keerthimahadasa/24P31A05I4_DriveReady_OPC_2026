# 🍰 Sweet Crumbs Home Bakery – AI Chatbot (Day 3)

## 📌 Project Overview

Sweet Crumbs Home Bakery is an AI-powered chatbot developed using Ollama, Gemma 3, and LangChain.

The chatbot acts as a friendly virtual assistant for a home bakery. It answers customer questions about cake prices, eggless cake availability, order requirements, and other bakery-related information.

It also maintains conversation history, allowing it to remember previous messages and provide context-aware responses.

## ✨ Features

- **AI-Powered Chatbot:** Uses the Gemma 3 (1B) language model through Ollama.
- **Bakery Information:** Provides information about available cakes and their prices.
- **Eggless Cake Availability:** Informs customers that all cakes have eggless versions.
- **Order Information:** Explains the 24-hour advance ordering requirement.
- **Conversation Memory:** Remembers previous messages during the conversation.
- **Multilingual Responses:** Supports English and Telugu according to the customer's language.
- **Plain Text Responses:** Provides simple responses without Markdown formatting.
- **CSV-Based Testing:** Tests chatbot responses using predefined questions and expected keywords.
- **Response Validation:** Displays PASS or FAIL results for each test case.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| Ollama | Runs the AI model |
| Gemma 3 (1B) | Large language model |
| LangChain | Manages prompts and conversations |
| ChatOllama | Connects LangChain with Ollama |
| CSV | Stores chatbot test cases |

## 🍰 Bakery Information

The chatbot uses the following predefined information:

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 each |

Additional information:
- Orders require 24 hours' notice.
- All cakes have eggless versions.
- The chatbot does not promise delivery times or locations.
- If information is unavailable, it responds with "I'll check with the owner."

## ⚙️ Installation and Setup

### Step 1: Open Google Colab

Create a new notebook using [Google Colab](https://colab.research.google.com/).

### Step 2: Install LangChain Ollama

```python
!pip install -qU langchain-ollama
```

### Step 3: Install Ollama

```python
!apt-get update -qq
!apt-get install -y zstd
!curl -fsSL https://ollama.com/install.sh | sh
```

### Step 4: Start the Ollama Server

```python
import subprocess
import time

server = subprocess.Popen(["ollama", "serve"])
time.sleep(5)
```

### Step 5: Download the Gemma 3 Model

```python
!ollama pull gemma3:1b
```

### Step 6: Initialize the Language Model

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:1b",
    temperature=0
)
```

### Step 7: Create the Chatbot

- Define the system prompt with bakery information and response rules.
- Create a chat prompt template using `ChatPromptTemplate`.
- Use `MessagesPlaceholder` to maintain conversation history.
- Create a LangChain chain using `StrOutputParser`.
- Define an `ask()` function to process customer questions and store conversation history.

### Step 8: Test the Chatbot

Ask questions such as:

```python
print(ask("Hi, I'm Ravi. Do you make eggless cakes?"))
print(ask("What's my name?"))
```

### Step 9: Run CSV-Based Tests

Create a CSV file named `test1.csv` containing questions and expected keywords.

Example:

```csv
question,must_include
"Do you provide eggless cakes?","eggless"
"What is the price of a plum cake?","500"
"What is the price of a chocolate cake?","650"
"What is the price of one cupcake?","80"
"How much advance notice is required?","24"
```

Run the testing function to evaluate the chatbot's responses.

## 💬 Sample Interaction

```text
You: Hi, I'm Ravi. Do you make eggless cakes?

Chatbot: Yes! We offer eggless versions
of all our cakes.

You: What's my name?

Chatbot: Your name is Ravi!
```

## 🧪 Testing

The project includes a CSV-based testing function.

It:
1. Reads test questions from `test1.csv`.
2. Sends each question to the chatbot.
3. Compares the response with the expected keyword.
4. Displays PASS or FAIL for each test.
5. Calculates the overall test success percentage.

Example output:

```text
PASS | Do you provide eggless cakes?
PASS | What is the price of a plum cake?
PASS | What is the price of a chocolate cake?

3/3 passed (100%)
```

*The actual results depend on the model's responses.*

## 📂 Project Structure

```text
Sweet-Crumbs-Chatbot/
│
├── Day3.ipynb
├── test1.csv
└── README.md
```

- `Day3.ipynb` – Contains the chatbot implementation and testing code.
- `test1.csv` – Contains predefined chatbot test cases.
- `README.md` – Project documentation.

## 🚀 Future Enhancements

- Integrate an online cake ordering system.
- Add customer details and order management.
- Connect the chatbot to a bakery database.
- Develop a web-based chatbot interface.
- Add WhatsApp integration for customer communication.
- Improve automated testing with more test cases.

## 🔒 Notes

- The Gemma 3 model runs through Ollama.
- No external API key is required for this setup.
- The Ollama server must be running while using the chatbot.
- Google Colab runtime must remain active during execution.
- The chatbot's knowledge is limited to the information provided in its system prompt.

## 🎯 Conclusion

The Sweet Crumbs Home Bakery chatbot demonstrates how open-source language models and LangChain can be used to build an AI-powered customer support assistant. By implementing conversation memory and automated testing, the project provides a foundation for developing smarter and more interactive bakery assistance systems.
