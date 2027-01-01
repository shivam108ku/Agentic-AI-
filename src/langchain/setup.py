import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from pprint import pprint



load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


#  Dimag bnao 
model = init_chat_model(
    "openai:openai/gpt-5.4-nano",
    base_url="https://ai-gateway.vercel.sh/v1",
    api_key=os.environ["AI_GATEWAY_API_KEY"],
    # Kwargs passed to the model:
    temperature=0.7,
    timeout=30,
    max_tokens=1000,
    max_retries=6,  # Default; increase for unreliable networks
)
# body bnao usme brain inject kro then
agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="You are a helpful teacher for me (Raj)",
)

messages = [
    SystemMessage(content='You are an assitant'),
    HumanMessage(content="who are you ?")
]

# Get ready for work

# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "kya haal h bhai"}]}
# )
# print(result["messages"][-1].content_blocks)




result = model.invoke(messages)
# print(result.text)
# print(result.id)
# print(result.content_blocks)
# print(result.tool_calls)

pprint(result)