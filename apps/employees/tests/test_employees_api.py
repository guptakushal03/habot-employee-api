import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from employees.models import Employee

pytestmark = pytest.mark.django_db


def get_token(client: APIClient, username: str, password: str) -> str:
    """Helper to get JWT access token."""
    response = client.post(
        "/api/auth/token/",
        {"username": username, "password": password},
        format="json",
    )
    assert response.status_code == 200
    return response.data["access"]


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    return User.objects.create_user(username="testuser", password="testpass123")


@pytest.fixture
def auth_client(api_client, user):
    token = get_token(api_client, "testuser", "testpass123")
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return api_client


@pytest.fixture
def employee():
    return Employee.objects.create(
        name="John Doe",
        email="john@example.com",
        department="Engineering",
        role="Developer",
    )


def test_auth_required_employee_list(api_client):
    """Endpoints must be protected; unauth users should get 401."""
    res = api_client.get("/api/employees/")
    assert res.status_code in [401, 403]


def test_create_employee_success(auth_client):
    payload = {
        "name": "Kushal Gupta",
        "email": "kushal@gmail.com",
        "department": "HR",
        "role": "Manager",
    }
    res = auth_client.post("/api/employees/", payload, format="json")
    assert res.status_code == 201
    assert res.data["name"] == "Kushal Gupta"
    assert res.data["email"] == "kushal@gmail.com"
    assert "date_joined" in res.data


def test_create_employee_duplicate_email(auth_client, employee):
    payload = {
        "name": "Someone Else",
        "email": "john@example.com",  # duplicate
        "department": "Sales",
        "role": "Analyst",
    }
    res = auth_client.post("/api/employees/", payload, format="json")
    assert res.status_code == 400
    assert "email" in res.data


def test_list_employees_pagination_default_10(auth_client):
    # create 12 employees
    for i in range(12):
        Employee.objects.create(
            name=f"Emp {i}",
            email=f"emp{i}@example.com",
            department="Engineering",
            role="Developer",
        )

    res = auth_client.get("/api/employees/")
    assert res.status_code == 200
    assert "results" in res.data
    assert len(res.data["results"]) == 10


def test_list_employees_filtering(auth_client):
    Employee.objects.create(
        name="HR Guy",
        email="hr@example.com",
        department="HR",
        role="Analyst",
    )
    Employee.objects.create(
        name="Sales Guy",
        email="sales@example.com",
        department="Sales",
        role="Analyst",
    )

    res = auth_client.get("/api/employees/?department=HR")
    assert res.status_code == 200
    assert all(emp["department"] == "HR" for emp in res.data["results"])


def test_retrieve_employee_success(auth_client, employee):
    res = auth_client.get(f"/api/employees/{employee.id}/")
    assert res.status_code == 200
    assert res.data["email"] == "john@example.com"


def test_retrieve_employee_404(auth_client):
    res = auth_client.get("/api/employees/999999/")
    assert res.status_code == 404


def test_update_employee_success(auth_client, employee):
    payload = {
        "name": "John Updated",
        "email": "john@example.com",
        "department": "Engineering",
        "role": "Manager",
    }
    res = auth_client.put(f"/api/employees/{employee.id}/", payload, format="json")
    assert res.status_code == 200
    assert res.data["name"] == "John Updated"
    assert res.data["role"] == "Manager"


def test_delete_employee_success(auth_client, employee):
    res = auth_client.delete(f"/api/employees/{employee.id}/")
    assert res.status_code == 204
    assert Employee.objects.filter(id=employee.id).count() == 0
