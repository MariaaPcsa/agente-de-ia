from fastapi import FastAPI
from fastapi.responses import FileResponse
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/ask")
def ask(q: str):
    from agent01.agent import root_agent
    
    response = root_agent.run(q)
    
    try:
        return {"response": response.output_text}
    except:
        return {"response": str(response)}