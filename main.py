# import requests
# from dataclasses import dataclass
# from langchain.chat_models import init_chat_model
# from dotenv import load_dotenv

# from langchain.tools import tool,ToolRuntime
# from langchain.agents import create_agent
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langgraph.checkpoint.memory import InMemorySaver
# Load env variables
# load_dotenv()
# @dataclass
# class Context:
#     user_id:str


# @dataclass
# class Response:
#     question_type: str
#     answer: str
#     summary: str
#     temperature_celcius: float
#     temperature_fahrenheit: float
#     humidity: int
#     wind_speed: str
#     forecast: list[str]
#     joke: str
#     commentary: str

# # Tool
# @tool
# def get_weather(city: str):
#     """Return weather information for a given city"""
    
#     response = requests.get(
#         f"https://wttr.in/{city}?format=j1"
#     )

#     return response.json()
# @tool('locate_user',description="Look up user's city based on the context")
# def locate_user(runtime:ToolRuntime[Context]):
#     match runtime.context.user_id:
#         case'ABC123':
#             return "Hyderabad"
#         case'DEF456':
#             return "Bengaluru"
#         case'GHI789':
#             return "Delhi"
#         case _:
#             return "unknown"    
# # Model
# model = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     temperature=0.1
# )
# checkpointer=InMemorySaver()
# # Agent
# agent = create_agent(
#     model=model,
#     tools=[get_weather, locate_user],
#    system_prompt=(
#     "You are a helpful and funny weather assistant. "

#     "For direct weather questions, provide accurate weather details "
#     "including summary, temperature, humidity, wind speed, and forecast. "

#     "Always include a short witty joke based specifically on the city's "
#     "weather conditions. The humor should feel observational, modern, "
#     "natural, and contextual instead of generic one-line jokes. "

#     "For follow-up conversational questions such as "
#     "'Is this usual?', 'Should I go outside?', "
#     "'Will it rain later?', or similar questions, "
#     "you must answer naturally using previous conversation memory and context. "
#     "If the user asks whether the weather is usual or expected, "
#     "use general knowledge and conversational reasoning to provide "
#     "a natural answer instead of saying you lack historical data. "
#     "You do not need exact climate records to answer casually."
#     "When answering follow-up questions, focus mainly on the answer field "
#     "instead of repeating the entire weather report again. "

#     "Do not repeat weather information unnecessarily if it was already "
#     "mentioned in the conversation."
#     "If follow-up context is missing, ask the user for clarification "
#     "instead of assuming a random location."

# ),
#     context_schema=Context,
#     response_format=Response,
#     checkpointer=checkpointer
# )
# config={'configurable':{'thread_id':'1'}}
# # Run agent
# response = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "What's the weather in?"
#             }
#         ]
#     },
#     config=config,
#     context=Context(
#         user_id="DEF456"
#     )
# )
# print(response['structured_response'])
# print(response['structured_response'].summary)
# print(response['structured_response'].temperature_celcius)

# config={'configurable':{'thread_id':'2'}}
# response = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "And is this usual?"
#             }
#         ]
#     },
#     config=config,
#     context=Context(
#         user_id="unknown"
#     )
# )
# print(response['structured_response'].answer)
# print(response)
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
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from langchain_core.messages import HumanMessage
# from base64 import b64encode

# load_dotenv()

# model = init_chat_model(
#     "gemini-2.0-flash",
#     model_provider="google_genai",
#     temperature=0.1
# )

# with open("ironmann.png", "rb") as f:
#     image_data = b64encode(f.read()).decode("utf-8")

# message = HumanMessage(
#     content=[
#         {
#             "type": "text",
#             "text": "Describe both images."
#         },

#         {
#             "type": "image_url",
#             "image_url": {
#                 "url": "https://images.unsplash.com/photo-1518770660439-4636190af475"
#             }
#         },

#         {
#             "type": "image_url",
#             "image_url": {
#                 "url": f"data:image/png;base64,{image_data}"
#             }
#         }
#     ]
# )

# response = model.invoke([message])

# print(response.content)

# from dotenv import load_dotenv
# from langchain_openai import OpenAIEmbeddings
# from langchain.agents import create_agent
# from langchain_community.vectorstores import FAISS
# from langchain_core.tools import create_retriever_tool

# load_dotenv()

# embeddings=OpenAIEmbeddings(model="text-embedding-3-large")
# texts=[
#     'Apple makes very good compuțers.',
#     'I believe Apple is innovative!',
#     'I love apples.',
#     'I am a fan of MacBooks.',
#     'I enjoy oranges.',
#     'I like Lenovo Thinkpads.',
#     'I think pears taste very good.',
#     "I like oranges.",
#     "Pears are tasty fruit.",
#     "I enjoy oranges and pears.",
#     "I think pears taste very good.",
#     "I like pears."
#     "I own three pairs of shoes.",
#     "I have two pairs of shorts.",
#     "I need to buy a new pair of socks.",
#     "This is my last pair."
# ]
# vector_store=FAISS.from_texts(texts,embedding=embeddings)
# print(vector_store.similarity_search("apples are my favourite food.",k=3))
# print(vector_store.similarity_search("I like my food hot.",k=3))
# 

# middle ware
# choose different system prompt ,different model based on the input context,summarize,rate limits  all sorts of things we can do with the middleware

# from dotenv import load_dotenv
# from langchain.agents import create_agent
# from langchain.agents.middleware import ModelRequest, ModelResponse, dynamic_prompt
# from dataclasses import dataclass

# load_dotenv()

# @dataclass
# class Context:
#     user_role: str

# @dynamic_prompt
# def user_role_prompt(request: ModelRequest) -> str:
#     user_role = request.runtime.context.user_role
#     base_prompt = "you are a helpful and very concise assistant."

#     match user_role:
#         case 'expert':
#             return f'{base_prompt} Provide detail techinical responses.'
#         case 'beginner':
#             return f'{base_prompt} Keep your explanations simple and basic.'
#         case 'child':
#             return f'{base_prompt} Explain everything as if you were literally talking to a five-year old.'
#         case _:
#             return f'{base_prompt}'

# agent = create_agent(
#     model='gpt-4.1-mini',
#     middleware=[user_role_prompt],
#     context_schema=Context
# )

# response = agent.invoke(
#     {
#         'messages': [
#             {
#                 'role': 'user',
#                 'content': 'Explain PCA'
#             }
#         ]
#     },
#     context=Context(user_role='child')
# )

# print(response)

# from dataclasses import dataclass
# from dotenv import load_dotenv
# from langchain.agents import create_agent
# from langchain.chat_models import init_chat_model
# from langchain.messages import SystemMessage,AIMessage,HumanMessage
# from langchain.agents.middleware import ModelRequest, ModelResponse,wrap_model_call
# load_dotenv()
# basic_model=init_chat_model(model='gpt-4o-mini')
# advanced_model=init_chat_model(model='gpt-4.1-mini')
# @wrap_model_call
# def dynamic_model_selection(request:ModelRequest,handeler)->ModelResponse:
#     message_count=len(request.state['messages'])
#     if message_count>3:
#         model=advanced_model
#     else:
#         model=basic_model
#     request.model=model
#     return handeler(request) 
# agent=create_agent(model=basic_model,middleware=[dynamic_model_selection])      
# response=agent.invoke(
#     {'messages':[
#         SystemMessage(content="You are a helpful assistant"),
#         HumanMessage(content="Hello, what is Python?,explain in 2 lines"),
#         HumanMessage(content="Hello, what is c?,explain in 2 lines"),
#         HumanMessage(content="Hello, what is c++?,explain in 2 lines"),
#         HumanMessage(content="Hello, what is java?,explain in 2 lines"),
        
#     ]}) #u will get different answers everytime
#     example in the first run this is the answer "Hello! Java is a popular, high-level programming language known for its platform independence and strong object-oriented features; it enables developers to write code that runs on any device with a Java Virtual Machine (JVM). Widely used for building enterprise applications, mobile apps (especially Android), and large systems, Java emphasizes portability, performance, and security.
# gpt-4.1-mini-2025-04-14"
# in the second run this is the asnwer "C++ is a powerful, high-level programming language that supports object-oriented, procedural, and generic programming paradigms. It is widely used for system/software development, game development, and performance-critical applications.
# gpt-4.1-mini-2025-04-14"
# the messages are many so it choose advanced model otherwise basic model
#  but the reason of this behaviour is Multiple `HumanMessage`s are treated as conversation history, not separate tasks, so the model usually focuses on the latest or most relevant message instead of answering all of them.

# The output changes between runs because LLMs are probabilistic models and can generate different valid responses even for the same input, especially when the prompt is ambiguous.

# print(response['messages'][-1].content)
# print(response['messages'][-1].response_metadata['model_name'])



from dataclasses import dataclass 
from dotenv import load_dotenv
from langchain. agents import create_agent
from langchain.agents.middleware import AgentMiddleware
from langchain.chat_models import init_chat_model
from langchain. agents. middleware import ModelRequest, ModelResponse, wrap_model_call 
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.prebuilt.chat_agent_executor import AgentState
import time
load_dotenv ()
class HooksDemo(AgentMiddleware):
    def __init__(self):
        super().__init__()
        self.start_time=0.0
    def before_agent(self,state:AgentState,runtime):
        self.start_time=time.time()
        print('before agent triggered')
    def before_model(self,state:AgentState,runtime):
        print('before model')   
    def after_model(self,response:ModelResponse,runtime):
        print('after model')
    def after_agent(self,state:AgentState,runtime):
        print('after_agent:',time.time()-self.start_time)
agent = create_agent(
    'gpt-4.1-mini',
    middleware=[HooksDemo()]
)

response = agent.invoke({
    'messages': [
        SystemMessage(content='You are a helpful assistant.'),
        HumanMessage(content='What is PCA?')
    ]
})

print(response['messages'][-1].content)     
    