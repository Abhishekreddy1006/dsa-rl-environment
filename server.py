from fastapi import FastAPI
from env import DSAEnv

app = FastAPI()
env = DSAEnv()

@app.get("/reset")
def reset():
    problem = env.reset()
    return {"problem": problem}

@app.post("/step")
def step(action: dict):
    result = env.step(action["answer"])
    return result
