from django.db import models

# Create your models here.
class Empleado(models.Model):
    username = models.CharField(max_length = 50, unique=False)
    email = models.EmailField(max_length=150, unique=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username