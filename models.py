from pydantic import BaseModel

class Action(BaseModel):
    answer: str

class Observation(BaseModel):
    problem: str

class State(BaseModel):
    step: int
