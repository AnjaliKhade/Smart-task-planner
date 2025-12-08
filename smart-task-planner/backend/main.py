from fastapi import FastAPI
from pydantic import BaseModel
from planner import generate_plan

app = FastAPI()

class GoalRequest(BaseModel):
    goal: str

@app.post("/generate-plan")
async def generate_plan_endpoint(request: GoalRequest):
    result = generate_plan(request.goal)
    return {"tasks": result}

@app.get("/")
async def root():
    return {"message": "Smart Task Planner API is running!"}
