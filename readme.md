# LLM Chat Framework

A lightweight Python framework for building LLM-powered chatbots using the Groq API. This project demonstrates prompt templates, conversation memory, and a modular object-oriented architecture.

## Features

- Modular LLM wrapper
- Prompt template management
- Conversation history (memory)
- Groq API integration
- Easy to extend with additional LLM providers

## Project Structure

```
LLM-Chat-Framework/
│── app.py
│── chatbot.py
│── history.py
│── llms.py
│── prompts.py
│── requirements.txt
│── .env.example
│── .gitignore
│── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/LLM-Chat-Framework.git
cd LLM-Chat-Framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Run the project:

```bash
python app.py
```

## Example

```python
from chatbot import chatBot

assistant = chatBot("groq")

response = assistant.chat(
    "persona",
    task="What is Machine Learning?"
)

print(response)
```

## Current Components

- **LLMS** – Handles communication with the Groq API.
- **Prompts** – Stores reusable prompt templates.
- **chatHistory** – Maintains conversation history.
- **chatBot** – Connects prompts, memory, and the LLM.

## Future Improvements

- Support for OpenAI and Gemini
- Streaming responses
- External prompt configuration
- Tool calling
- RAG (Retrieval-Augmented Generation)
- CLI interface

## License

This project is licensed under the MIT License.