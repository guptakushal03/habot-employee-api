from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    CRUD API for Employees
    - Requires authentication
    - Supports filtering by department and role
    - Pagination: 10 per page (global setting)
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]

    # Filtering and searching
    filterset_fields = ["department", "role"]
    search_fields = ["name", "email", "department", "role"]
    ordering_fields = ["date_joined", "name", "email"]
    ordering = ["-date_joined"]
