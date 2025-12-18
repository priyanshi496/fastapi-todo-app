from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

# SQLAlchemy needs a special base class to understand:

# The class is a DB table

# The attributes are DB columns

# How to map Python objects → DB rows

# declarative_base() provides that power.

# Without it, SQLAlchemy would not know that Task should become a table.

Base = declarative_base()   
class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)
    
    
# This is stored in database.
# Its job is to:

# Create table in PostgreSQL

# Insert, update, delete rows

# Define column types (INT, TEXT, BOOLEAN, etc.)