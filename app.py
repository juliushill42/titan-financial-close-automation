from fastapi import FastAPI
from agent import Agent32
app = FastAPI(title="Financial-Close-Automation")
agent = Agent32()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
