from fastapi import FastAPI

app = FastAPI()
task = ["study fastapi"]


@app.get("/")
def home():
    return {"message": " My first Api project as newbie"}


@app.get("/task")
def task1():
    return {"task": task}


@app.get("/name")
def name():
    return {"name": "pretha"}


@app.post("/task")
def addtask(new_task: dict):
    task.append(new_task)
    return {"message": "task added successfully", "task": task}