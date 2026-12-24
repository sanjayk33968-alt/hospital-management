from django.contrib import admin
from .models import *
for model in [Department, Staff, Patient, Appointment, Ward, Admission, Invoice, MedicalRecord, Medicine, Prescription]:
    admin.site.register(model)
