from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

import os
from dotenv import load_dotenv

# 🔐 Carregar variáveis de ambiente
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

# 🚀 Criar app FastAPI
app = FastAPI()

# 🌐 Liberar CORS (para HTML externo funcionar)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🤖 Criar agente
root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[google_search]
)

# 🏠 Rota inicial
@app.get("/")
def home():
    return {"status": "ok"}

# 🤖 Rota do agente
@app.get("/ask")
def ask(q: str):
    try:
        response = root_agent.run(q)
        return {"response": str(response)}
    except Exception as e:
        return {"error": str(e)}