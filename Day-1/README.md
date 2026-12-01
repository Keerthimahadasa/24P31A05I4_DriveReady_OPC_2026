# AI-Powered Chatbot Using Groq API

## Project Overview
This project demonstrates how to build AI-powered applications using the Groq API and the OpenAI Python SDK. It contains two examples:
1. **AI Joke Generator:** Generates funny jokes based on user prompts.
2. **Sweet Crumbs Home Bakery Assistant:** An AI-powered customer support chatbot that answers bakery-related questions using predefined business information and instructions.

## Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python SDK
- GPT-OSS-20B Model

## Features

### 1. AI Joke Generator
- Generates jokes using AI.
- Uses system and user prompts.
- Produces creative and humorous responses.

### 2. Sweet Crumbs Home Bakery Assistant
- Acts as a virtual bakery assistant.
- Provides cake prices and product information.
- Answers questions about eggless cake availability.
- Informs customers about the 24-hour advance-order requirement.
- Responds in English or Telugu based on the customer's language.
- Keeps responses short, friendly, and informative.
- Avoids making promises about delivery times.

## Bakery Information

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

**Additional Information:**
- All cakes have eggless versions.
- Orders require 24 hours' notice.
- Unknown queries are referred to the bakery owner.

## Installation and Setup

### Step 1: Install the required library
```python
!pip install -q openai
```

### Step 2: Import libraries
```python
from google.colab import userdata
from openai import OpenAI
```

### Step 3: Configure Groq API
Create an API key from [Groq Console](https://console.groq.com/keys).

Add the API key to Google Colab Secrets with the name `GroqApi`.

```python
client = OpenAI(
    api_key=userdata.get("GroqApi"),
    base_url="https://api.groq.com/openai/v1"
)
```

### Step 4: Run the Code
Execute the notebook cells in order to generate jokes and interact with the bakery assistant.

## Sample Input

**User:** Can I get an eggless cake today evening?

## Sample Output

"I'm sorry, but we need 24-hour notice for orders. Eggless cakes are available, but we can't take today's evening order. I'll check with the owner for any possible arrangements."

## Token Usage
The project also displays API usage information, including:
- Prompt tokens
- Completion tokens
- Total tokens

This helps understand the token consumption of each API request.

## Project Structure
```text
AI-Chatbot/
│
├── AI_Chatbot.ipynb
└── README.md
```

## Future Enhancements
- Accept dynamic customer questions.
- Add more bakery products and pricing details.
- Integrate WhatsApp or a website chat interface.
- Add order collection and customer details.
- Support more regional languages.

## Conclusion
This project demonstrates the use of Large Language Models (LLMs) through the Groq API to build simple AI applications. It shows how prompt engineering can customize AI responses for different purposes, from entertainment to business customer support.