from fastapi import FastAPI
from agent01.agent import root_agent

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok"}

@app.get("/ask")
def ask(q: str):
    try:
        response = root_agent.run(q)
        return {"response": str(response)}
    except Exception as e:
        return {"error": str(e)}