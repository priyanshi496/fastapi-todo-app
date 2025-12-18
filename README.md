# FastAPI Todo List

A simple todo list REST API built with FastAPI and PostgreSQL.

## Features

- Create, read, update, and delete tasks
- PostgreSQL database integration
- Data validation with Pydantic
- Automatic API documentation

## Requirements

- Python 3.7+
- PostgreSQL database

## Installation

1. Clone the repository:
```bash
git clone https://github.com/priyanshi496/fastapi-todo-app.git
cd fastapi-todo-app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up PostgreSQL database:
   - Create a database named `todoapp`
   - Update database credentials in `database.py` if needed

4. Run the application:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get task by ID |
| POST | `/tasks` | Create new task |
| PUT | `/tasks/{task_id}` | Update task |
| DELETE | `/tasks/{task_id}` | Delete task |

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Project Structure

```
├── main.py              # FastAPI application and routes
├── models.py            # Pydantic models for validation
├── database.py          # Database connection setup
├── database_models.py   # SQLAlchemy database models
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Example Usage

### Create a task:
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "Buy groceries", "completed": false}'
```

### Get all tasks:
```bash
curl "http://localhost:8000/tasks"
```

## Technologies Used

- **FastAPI** - Modern web framework for building APIs
- **PostgreSQL** - Relational database
- **SQLAlchemy** - SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server implementation
