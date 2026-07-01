from django.db import models

# Create your models here.
class Patient(models.Model):
    first_name = models.CharField(max_length=64)
    last_name = models.CharField(max_length=64)
    username = models.CharField(max_length=64, unique=True)
    password = models.CharField(max_length=128)
    age = models.PositiveIntegerField()
    blood_group = models.CharField(max_length=5)
    disease = models.CharField(max_length=100, blank = True)
    doctor_name = models.CharField(max_length=64)
    address = models.TextField(blank=True)
    contact_no = models.CharField(max_length=10)

    def __str__(self):
        return self.username