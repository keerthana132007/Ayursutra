from django.contrib import admin
from .models import Patient, Therapy, PatientTherapy

admin.site.register(Patient)
admin.site.register(Therapy)
admin.site.register(PatientTherapy)
# Register your models here.
