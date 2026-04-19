from agent import do_actions
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class action_type(BaseModel):
    name: str
    param: list[int | str | tuple]

@app.post('/agent')
def run_actions(list_of_actions: list[action_type]):
    print("list action", list_of_actions)
    do_actions(list_of_actions)
    return "cocu"