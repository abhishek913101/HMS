from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Patient(models.Model):
    name = models.CharField(max_length=30)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10)
    contact = models.CharField(max_length=15)
    def __str__(self):
        return self.name
    
class Doctor(models.Model):
    name = models.CharField(max_length=30)
    specilization = models.CharField(max_length=30)
    contact = models.CharField(max_length=15)
    def __str__(self):
        return self.name

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    description = models.TextField(blank=True)
    class Meta:
        unique_together = ('doctor','date','time')
    def __str__(self):
        return self.date  