# Todo App

A simple Todo application built with FastAPI backend and a web interface.
#test

## Features

- Create, read, update, and delete todo tasks
- Mark tasks as complete/incomplete
- Web interface to view tasks
- REST API with automatic documentation

## Structure

- `backend/` - FastAPI backend application
- `gui/` - GUI application (if applicable)
- `data/` - Data storage

## Running the Application

1. Install dependencies:

   ```bash
   pip install fastapi uvicorn
   ```

2. Start the server:

   ```bash
   uvicorn backend.main:app --reload
   ```

3. Access the application:
   - Web interface: http://localhost:8000/web
   - API documentation: http://localhost:8000/docs
   - API root: http://localhost:8000/

## API Endpoints

- `GET /tasks` - List all tasks
- `POST /tasks` - Create a new task
- `PATCH /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task
- `GET /web` - Web interface
- `GET /health` - Health check

## Development

The application uses:

- FastAPI for the web framework
- Pydantic for data validation
- JSON file storage for persistence
