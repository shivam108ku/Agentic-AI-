import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def ask_groq(question: str) -> str:
    print("Answering question using Groq API...")
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    question = "In one short sentence, what does an AI agent do that a plain chatbot can't?"
    print(ask_groq(question))