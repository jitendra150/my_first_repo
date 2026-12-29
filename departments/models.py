from django.db import models

# Create your models here.

class Departments(models.Model):
    name = models.CharField(max_length=150,unique=True)
    code = models.CharField(max_length=50,unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    #this is dempartment model

    def __str__(self):
        return self.name
    