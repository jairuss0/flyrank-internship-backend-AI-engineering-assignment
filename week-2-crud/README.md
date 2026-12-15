## W2 · A1 — Build your first CRUD API

A small REST API that manages a to-do list. You can create, read, update and
delete tasks. Data is stored in memory, so it resets when the server restarts.

## How to run it

1. Install Python 3.11+ and [uv](https://docs.astral.sh/uv/).
2. Clone the repo and move into the project folder
   ```bash
        git clone https://github.com/jairuss0/flyrank-internship-backend-AI-engineering-assignment.git
        cd flyrank-internship-backend-AI-engineering-assignment/week-2-crud
   ```
3. Start the server:

   ```bash
   uv run fastapi dev app/main.py
   ```
4. Open http://localhost:8000/docs in your browser.


## Endpoints

| Method | Path | Description | Status codes |
|--------|------|-------------|--------------|
| GET | `/` | API info (name, version, endpoints) | 200 |
| GET | `/health` | Health check | 200 |
| GET | `/tasks` | List all tasks | 200 |
| GET | `/tasks/{id}` | Get a single task by ID | 200, 404 |
| POST | `/tasks` | Create a new task | 201, 400 |
| PUT | `/tasks/{id}` | Update a task's title and/or done status | 200, 400, 404 |
| DELETE | `/tasks/{id}` | Delete a task | 204, 404 |

## Example request


```bash
curl -i http://localhost:8000/tasks/1
```


```text
HTTP/1.1 200 OK
server: uvicorn
content-length: 38
content-type: application/json

{"id":1,"title":"Task 1","done":false} 
```

## Swagger UI

![Swagger UI showing the Task CRUD API endpoints](screenshots/image.png)