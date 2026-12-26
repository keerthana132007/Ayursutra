from django.db import models
class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    patient_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()
    medical_history = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    

        
        

class Therapy(models.Model):
    therapy_id = models.AutoField(primary_key=True)
    therapy_name = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.PositiveIntegerField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.therapy_name

class PatientTherapy(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    therapy = models.ForeignKey('main.Therapy', on_delete=models.CASCADE)
    assigned_date = models.DateField()
    status = models.CharField(max_length=20, default='Assigned')

    def __str__(self):
        return f"{self.patient.full_name} - {self.therapy.therapy_name}"




# Create your models here.
