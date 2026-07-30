from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str

@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}

@app.get("/items")
def get_items():
    return [{"id": 1, "name": "Demo Item"}]
