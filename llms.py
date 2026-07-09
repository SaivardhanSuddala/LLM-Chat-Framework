import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class LLMS:
    def __init__(self, LLM_Provider):
        self.LLM_Provider = LLM_Provider

        if LLM_Provider == "groq":
            self.modelname = "llama-3.3-70b-versatile"
            self.temperature = 0.3
            self.max_tokens = 2048
            self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        else:
            print("Sorry LLM is not available Yet")

    def generate(self, messages):
        message = self.client.chat.completions.create(
            model=self.modelname,
            messages=messages,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )

        return message.choices[0].message.content