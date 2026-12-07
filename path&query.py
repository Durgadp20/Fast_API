from fastapi import FastAPI

app = FastAPI(
    title = "This is my first api",
    description = "this is my api development"
)

TODOS: list[dict] = [
    {"id" : 1,"title" : "Container","done":False},
    {"id" : 2,"title" : "Insect","done":True},
    {"id" : 3,"title" : "Repaint ","done":True},
    {"id" : 4,"title" : "File","done":False}
    
]

@app.get("/home")
def home():
    return "welcome to techsimplus  "

@app.get("/todos")
def todos():
    return TODOS

@app.get("/todo/{todo_id}")
def todo(todo_id : int):
    return f"todo id is {todo_id}"