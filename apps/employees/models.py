from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    role = models.CharField(max_length=100, blank=True, null=True)
    date_joined = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return f"{self.name} ({self.email})"
