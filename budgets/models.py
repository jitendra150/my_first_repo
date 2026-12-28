from django.db import models
from departments.models import Departments

# Create your models here.


class Budget(models.Model):
    department = models.ForeignKey(
        Departments,
        on_delete=models.CASCADE,
        related_name='budgets'
    )
    financial_year = models.CharField(max_length=9)

    allocated_amount = models.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.department.name} - {self.financial_year}"