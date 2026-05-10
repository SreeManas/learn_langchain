import requests
from dataclasses import dataclass
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

from langchain.tools import tool,ToolRuntime
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
# Load env variables
load_dotenv()
@dataclass
class Context:
    user_id:str


@dataclass
class Response:
    summary:str
    temperature_celcius:float
    temperature_fahrenheit:float
    humidity:int
    wind_speed:str
    forecast:list

# Tool
@tool
def get_weather(city: str):
    """Return weather information for a given city"""
    
    response = requests.get(
        f"https://wttr.in/{city}?format=j1"
    )

    return response.json()
@tool('locate_user',desscription="Look up user's city based on the context")
def locate_user(runtime:ToolRuntime[Context]):
    match runtime.context.user_id:
        case'ABC123':
            return "Hyderabad"
        case'DEF456':
            return "Bengaluru"
        case'GHI789':
            return "Delhi"
        case _:
            return "unknown"
    
# Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.7
)

# Agent
agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt=(
        "You are a helpful assistant who always "
        "cracks technical computer science jokes "
        "while remaining helpful."
    )
)

# Run agent
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What's the weather in Hyderabad?"
            }
        ]
    }
)

# print(response['messages'][-1].content)
# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model

# load_dotenv()

# model = init_chat_model(
#     "gemini-2.5-flash",
#     model_provider="google_genai",
#     temperature=0.1,
#     google_api_key=os.getenv("GOOGLE_API_KEY")
# )

# response = model.invoke("Hello, what is Python?")

# print(response.content)
# import os
# from langchain.messages import HumanMessage, AIMessage, SystemMessage
# load_dotenv()

# model = init_chat_model(
#     model="mistral-medium-2508",
#     model_provider="mistralai",
#     api_key=os.getenv("MISTRAL_API_KEY"),
#     temperature=0.1
# )
# conversation = [
#     SystemMessage(content="You are a helpful assistant"),
#     HumanMessage(content="Hello, what is Python?"),
#     AIMessage("Python is a high-level, interpreted, and general-purpose programming language."),
#     HumanMessage('when was it released')
# ]
# response = model.invoke(conversation)
# for chunk in model.stream('Hello,what is python?'):
#     print(chunk.text, end='', flush=True)