# LangChain Crash Course Learning

Started learning LangChain, LangGraph, Gemini API integration, tools, and AI agents.

## Date
10 May 2026

---

# What I Learned Today

## 1. Gemini API Setup
- Configured Gemini API using `.env`
- Used `python-dotenv`
- Connected Gemini with LangChain

---

## 2. LangChain Basics
- Initialized chat models
- Used `invoke()`
- Streamed responses
- Worked with conversations/messages

---

## 3. AI Agents
Built a weather assistant agent using:
- LangChain agents
- custom tools
- Gemini model

---

## 4. Custom Tools
Created:
- `get_weather()` tool using `wttr.in`
- `locate_user()` tool using `ToolRuntime`

---

## 5. Dataclasses
Used dataclasses for:
- Context management
- Structured response formatting

---

## 6. Debugging Experience
Learned how to debug:
- environment variables
- API key loading
- provider configuration
- model initialization
- LangChain package issues

---

# Technologies Used

- Python
- LangChain
- LangGraph
- Gemini API
- Mistral API
- Requests
- VS Code
- uv

---

# Current Progress

✅ Gemini integration working  
✅ Mistral integration working  
✅ Custom tools working  
✅ Weather agent working  
✅ Streaming responses working  

---

# Next Goals

- Learn RAG
- Build PDF chatbot
- Learn vector databases
- Build FastAPI backend
- Deploy AI applications

---

# Notes

This repository is part of my AI engineering learning journey.


# Learn LangChain & AI Engineering

This repository contains my hands-on learning journey with:

- LangChain
- AI Agents
- Middleware
- RAG (Retrieval-Augmented Generation)
- Vector Databases
- Embeddings
- Structured Outputs
- Memory & Checkpointing
- Multimodal Inputs (Images)
- Dynamic Prompting
- Dynamic Model Routing

---

# What I Learned

## 1. LangChain Basics
- Creating chat models
- Using OpenAI and Gemini APIs
- Invoking models
- Streaming responses

---

## 2. AI Agents
- Building agents using `create_agent`
- Tool calling
- Runtime context
- Agent memory
- Structured responses

---

## 3. Middleware
Implemented:
- Dynamic prompts based on user role
- Dynamic model selection
- Agent lifecycle hooks

Examples:
- Beginner vs Expert explanations
- Automatic model switching based on message count

---

## 4. Weather Assistant Project
Built an AI weather assistant with:
- Weather API integration
- Context-aware location lookup
- Follow-up conversational memory
- Structured outputs
- Contextual weather jokes

---

## 5. Multimodal AI
Worked with:
- Image inputs
- Online image URLs
- Base64 encoded local images
- Gemini/OpenAI multimodal APIs

---

## 6. Embeddings & Vector Search
Learned:
- OpenAI embeddings
- FAISS vector database
- Semantic similarity search
- Vector retrieval behavior
- RAG foundations

---

# Technologies Used

- Python
- LangChain
- LangGraph
- OpenAI API
- Gemini API
- FAISS
- dotenv

---

# Important Learnings

- Multiple `HumanMessage`s are treated as conversation history, not separate tasks.
- LLM outputs are probabilistic and may differ between runs.
- Retrieval quality directly impacts RAG answer quality.
- Middleware can dynamically modify model behavior at runtime.
- Vector search is semantic, not exact keyword matching.

---

# Current Status

Completed:
- LangChain crash course
- Middleware concepts
- Embeddings & vector stores
- Multimodal basics

Currently Learning:
- RAG systems
- Retrieval pipelines
- Advanced AI engineering concepts

---

# Run Project

Install dependencies:

```bash
uv sync