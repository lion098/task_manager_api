# Task Manager REST API

A backend REST API built with Django REST Framework and PostgreSQL for managing personal tasks with JWT authentication.

-----------------------------------------------------------------------

## Features
    - User Registration
    - JWT Authentication
    - Refresh Token Authentication
    - Create Tasks
    - Update Tasks
    - Delete Tasks
    - Task Filtering
    - Task Searching
    - Task Ordering
    - Pagination
    - Swagger API Documentation

-----------------------------------------------------------------------

## Tech Stack
    - Python
    - Django
    - Django REST Framework
    - PostgreSQL
    - Simple JWT
    - drf-spectacular
    - Postman

-----------------------------------------------------------------------

## API Endpoints

### Authentication

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/api/register/` | Register User |
| POST | `/api/token/` | Get JWT Token |
| POST | `/api/token/refresh/` | Refresh Access Token |

### Tasks

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/tasks/` | Get Tasks |
| POST | `/api/tasks/` | Create Task |
| GET | `/api/tasks/{id}/` | Get Single Task |
| PUT | `/api/tasks/{id}/` | Update Task |
| DELETE | `/api/tasks/{id}/` | Delete Task |

-----------------------------------------------------------------------

## Filtering Examples

```bash
/api/tasks/?status=pending
/api/tasks/?priority=high
/api/tasks/?search=django
/api/tasks/?ordering=-created_at
```

-----------------------------------------------------------------------

## Swagger Documentation

Swagger UI:

```text
http://127.0.0.1:8000/api/swagger
```

-----------------------------------------------------------------------

## Postman Collection

Postman collection is included in the project root directory:

```text
Task_Manager_API.postman_collection.json
```

-----------------------------------------------------------------------

## Screenshots

### Swagger Home 
![Swagger Home](screenshots/swagger-home.png)

### Swagger Authorized
![Swagger Authorized](screenshots/swagger-authorized.png)

### Postman Collection
![Postman Collection](screenshots/postman-collection.png)

### Create Task
![Create Task](screenshots/create-task.png)

### Filter Task
![Filter Task](screenshots/filter-tasks.png)

-----------------------------------------------------------------------

## Installation

```bash
git clone https://github.com/lion098/task_manager_api.git

cd task_manager_api

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

-----------------------------------------------------------------------

## Run Server

```bash
python manage.py runserver
```