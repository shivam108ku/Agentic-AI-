from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


agent = create_agent(
    model="groq:openai/gpt-oss-120b",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

# Conversation memory (poori chat history yahan save hogi)
messages = []

print("AI Chat started! Band karne ke liye 'exit' likho.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in ["exit", "quit"]:
        print("Bye!")
        break

    if not user_input.strip():
        continue

    messages.append({"role": "user", "content": user_input})

    result = agent.invoke({"messages": messages})
    messages = result["messages"]

    print(f"AI: {messages[-1].text}\n")
