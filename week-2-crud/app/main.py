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
               