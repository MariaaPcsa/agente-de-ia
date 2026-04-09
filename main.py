from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

# ✅ Servir HTML
@app.get("/")
def home():
    return FileResponse("static/index.html")

# ✅ API do agente
@app.get("/ask")
def ask(q: str):
    from agent01.agent import root_agent
    response = root_agent.run(q)
    return {"response": str(response)}