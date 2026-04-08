from fastapi import FastAPI
from agent01.agent import root_agent

app = FastAPI()

@app.get("/ask")
def home():
    return {"message": "Agent01 rodando 🚀"}

@app.get("/ask")
def ask(q: str):
    try:
        response = root_agent.run(q)
        return {"response": response}
    except Exception as e:
        return {"error": str(e)}