# FastAPI Todo List Application with PostgreSQL

from fastapi import FastAPI          # Web framework for building APIs
from models import Tasks             # Pydantic model for data validation
from database import SessionLocal    # Database session factory
import database_models               # SQLAlchemy database models

# Create FastAPI application instance
app = FastAPI(title="Todo API", description="Simple todo list API")

# Sample data for initial database population
tasks = [
    Tasks(title="Task 1", completed=False),
    Tasks(title="Task 2", completed=True),
    Tasks(title="Task 3", completed=False),
]

def init_db():
    """Initialize database with sample data if empty"""
    db = SessionLocal()  # Create database session
    if db.query(database_models.Task).count() == 0:  # Check if table is empty
        for task in tasks:
            # Create database model instance from Pydantic model
            db_task = database_models.Task(title=task.title, completed=task.completed)
            db.add(db_task)      # Add to session
        db.commit()              # Save changes to database
    db.close()                   # Close session

init_db()  # Initialize database on startup

@app.get("/tasks")
def get_tasks():
    """Get all tasks from database"""
    db = SessionLocal()                              # Create session
    db_tasks = db.query(database_models.Task).all()  # Query all tasks
    db.close()                                       # Close session
    return db_tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """Get specific task by ID"""
    db = SessionLocal()  # Create session
    # Query task by ID using filter
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    db.close()           # Close session
    if not task:
        return {"error": "Task not found"}
    return task

@app.post("/tasks")
def create_task(task: Tasks):
    """Create new task in database"""
    db = SessionLocal()  # Create session
    # Create database model from Pydantic model (ID auto-generated)
    db_task = database_models.Task(title=task.title, completed=task.completed)
    db.add(db_task)      # Add to session
    db.commit()          # Save to database
    db.refresh(db_task)  # Refresh to get auto-generated ID for python object to know the new id
    db.close()           # Close session
    return db_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Tasks):
    """Update existing task by ID"""
    db = SessionLocal()  # Create session
    # Find task by ID
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    if not task:
        db.close()
        return {"error": "Task not found"}
    # Update task fields
    task.title = updated_task.title
    task.completed = updated_task.completed
    db.commit()          # Save changes
    db.close()           # Close session
    return {"message": "Task updated successfully"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete task by ID"""
    db = SessionLocal()  # Create session
    # Find task by ID
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    if not task:
        db.close()
        return {"error": "Task not found"}
    db.delete(task)      # Mark for deletion
    db.commit()          # Execute deletion
    db.close()           # Close session
    return {"message": "Task deleted successfully"}