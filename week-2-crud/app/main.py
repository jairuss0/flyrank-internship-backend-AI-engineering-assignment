from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import JSONResponse

task = [
    {"id": 1, "title": "Task 1", "done": False},
    {"id": 2, "title": "Task 2", "done": True},
    {"id": 3, "title": "Task 3", "done": False},
]

app = FastAPI(
    title="Assignment: Week 2 CRUD API",
    description="author: Castalla, version: 1.0",
)


@app.get("/", summary="Root Endpoint", description="Returns the name and version of the API.", tags=["Root"])
async def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health", summary="Health Check", description="Returns the health status of the API.", tags=["Health"])
async def health():
    return {"status": "ok"}


@app.get("/tasks", summary="Get all tasks", description="Returns a list of all tasks in the system.", tags=["Tasks"])
async def get_tasks():
    return task


@app.get("/tasks/{id}", summary="Get a task by ID", description="Returns a specific task by its ID.", tags=["Tasks"])
async def get_task(id: int):
    for t in task:
        if t["id"] == id:
            return t
    return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})


@app.post("/tasks", summary="Create a new task", description="Creates a new task in the system.", tags=["Tasks"])
async def create_task(new_task: dict):
    # check if the new task does have an unkown field submitted
    if any(key not in ["title", "done"] for key in new_task.keys()):
        raise HTTPException(status_code=400, detail="Unknown field submitted")

    if not new_task.get("title") or str(new_task.get("title")).strip() == "":
        raise HTTPException(status_code=400, detail="Title is required")

    new_task["id"] = max([t["id"] for t in task], default=0) + 1 
    new_task["done"] = False
    task.append(new_task)

    return JSONResponse(status_code=201, content=new_task)


@app.put("/tasks/{id}", summary="Update a task", description="Updates an existing task in the system.", tags=["Tasks"])
async def update_task(id: int, updated_task: dict):

    if id not in [t["id"] for t in task]:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})

    # check if body is empty
    if not updated_task:
        raise HTTPException(status_code=400, detail="Request body is empty")

    # check if title is empty string and does not contain non-string values
    if "title" in updated_task and (
        not isinstance(updated_task["title"], str)
        or updated_task["title"].strip() == ""
    ):
        raise HTTPException(status_code=400, detail="Title must be a non-empty string")

    # check if done is a boolean
    if "done" in updated_task and not isinstance(updated_task["done"], bool):
        raise HTTPException(status_code=400, detail="Done must be a boolean")

    # check if the updated task does have an unkown field submitted
    if any(key not in ["title", "done"] for key in updated_task.keys()):
        raise HTTPException(status_code=400, detail="Unknown field submitted")

    newtask = None
    for t in task:
        if t["id"] == id:
            if "title" in updated_task:
                t["title"] = updated_task["title"]
            if "done" in updated_task:
                t["done"] = updated_task["done"]
            newtask = t
    return JSONResponse(status_code=200, content=newtask)

@app.delete("/tasks/{id}", summary="Delete a task", description="Deletes an existing task from the system.", tags=["Tasks"])
async def delete_task(id: int):
    for t in task:
        if t["id"] == id:
            task.remove(t)
            return JSONResponse(status_code=204, content=None)
    return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})