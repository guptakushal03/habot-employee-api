# Habot Employee Management API (Hiring Project)

A production-ready REST API built with **Django REST Framework** for managing employees in a company.
It implements secure CRUD operations with **JWT Authentication**, filtering, pagination, validation, automated tests, and API documentation.

---

## Features

- JWT Token Authentication (secured endpoints)
- Employee CRUD REST API (Create, List, Retrieve, Update, Delete)
- Validation:
  - `name` cannot be empty
  - `email` must be valid + unique
- Error Handling (RESTful status codes):
  - 201 Created
  - 400 Bad Request
  - 404 Not Found
  - 204 No Content
- Filtering: 
  - `/api/employees/?department=HR`
  - `/api/employees/?role=Developer`
- Pagination:
  - Default 10 results per page: `/api/employees/?page=2`
- Automated tests (pytest): includes edge cases like duplicate email
- Swagger API documentation

---

## Tech Stack

- Python 3.10+
- Django + Django REST Framework
- PostgreSQL
- JWT: djangorestframework-simplejwt
- Filtering: django-filter
- API Docs: drf-spectacular
- Testing: pytest, pytest-django

---

## Setup Instructions (Local)

### 1) Clone / Download
```bash
git clone https://github.com/guptakushal03/habot-employee-api.git
cd habot-employee-api
```

### 2) Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3) Install Dependencies
```bash
pip install -r requirements.txt
```

### 4) Configure Environment Variables
Create a `.env` file in the project root:

```env
DEBUG=True
SECRET_KEY=change-this-to-any-random-string

DB_NAME=habot_employee_db
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=5432
```

### 5) Database Setup
Create database in PostgreSQL:

```sql
CREATE DATABASE habot_employee_db;
```

### 6) Run Migrations
```bash
python manage.py migrate
```

### 7) Create Superuser (for admin/login)
```bash
python manage.py createsuperuser
```

### 8) Start Server
```bash
python manage.py runserver
```

---

## Authentication (JWT)

### Obtain Token
`POST /api/auth/token/`

Example request body:
```json
{
  "username": "superuser_username",
  "password": "superuser_password"
}
```

Response:
```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

Use the token in requests:
```
Authorization: Bearer <access_token>
```

---

## API Endpoints

### Employee Endpoints (Auth Required)

- Create Employee: `POST /api/employees/`
- List Employees: `GET /api/employees/`
- Retrieve Employee: `GET /api/employees/{id}/`
- Update Employee: `PUT /api/employees/{id}/`
- Delete Employee: `DELETE /api/employees/{id}/`

Filtering:
- `/api/employees/?department=HR`
- `/api/employees/?role=Developer`

Pagination:
- `/api/employees/?page=2`

---

## API Documentation
Swagger UI:
- http://127.0.0.1:8000/api/docs/

ReDoc:
- http://127.0.0.1:8000/api/redoc/

---

## Running Tests
```bash
pytest
```

Example output:
```
9 passed in X.XXs
```

---

## Notes
All employee endpoints are secured using JWT authentication and follow RESTful standards with proper status codes and validations.
