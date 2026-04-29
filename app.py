
from fastapi import FastAPI
from pydantic import BaseModel
from system import MultiAgentSystem

app = FastAPI()
system = MultiAgentSystem()

class TaskRequest(BaseModel):
    task: str

@app.post("/run")
def run_task(req: TaskRequest):
    result = system.run(req.task)
    return {"result": result}
