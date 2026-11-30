from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import JSONResponse
task = [
    {
        "id": 1,
        "title": "Task 1",
        "done": False
    },
    {
        "id": 2,
        "title": "Task 2",
        "done": True
    },
    {
        
        "id": 3,
        "title": "Task 3",
        "done": False
    }
]

app = FastAPI()

@app.get("/")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
async def health():
    return { "status": "healthy" }


@app.get("/tasks")
async def get_tasks():
    return task

@app.get("/tasks/{id}")
async def get_task(id: int):
    for t in task:
        if t["id"] == id:
            return t
    return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
               
@app.post("/tasks")
async def create_task(new_task: dict):
    # check if the new task does have an unkown field submitted
    if any(key not in ["title", "done"] for key in new_task.keys()):
        raise HTTPException(status_code=400, detail="Unknown field submitted")
   
    if not new_task.get("title") or str(new_task.get("title")).strip() == "":
        raise HTTPException(status_code=400, detail="Title is required")
    
    new_task["id"] = len(task) + 1
    new_task["done"] = False
    task.append(new_task)
  
    return JSONResponse(status_code=201, content=new_task)

    