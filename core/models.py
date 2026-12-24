from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Staff(models.Model):
    TYPES = [('doctor','Doctor'),('nurse','Nurse'),('receptionist','Receptionist'),('lab','Lab technician'),('pharmacist','Pharmacist'),('admin','Admin')]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='staff_profile', null=True, blank=True)
    staff_id = models.CharField(max_length=20, unique=True)
    staff_type = models.CharField(max_length=20, choices=TYPES, default='doctor')
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='staff')
    phone = models.CharField(max_length=20, blank=True)
    specialization = models.CharField(max_length=120, blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return f'{self.display_name} · {self.get_staff_type_display()}'
    @property
    def display_name(self): return self.user.get_full_name() if self.user else self.staff_id

class Patient(models.Model):
    GENDERS = [('M','Male'),('F','Female'),('O','Other')]
    BLOOD = [('A+','A+'),('A-','A-'),('B+','B+'),('B-','B-'),('AB+','AB+'),('AB-','AB-'),('O+','O+'),('O-','O-')]
    patient_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100); last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(); gender = models.CharField(max_length=1, choices=GENDERS)
    blood_group = models.CharField(max_length=3, choices=BLOOD, blank=True)
    phone = models.CharField(max_length=20); email = models.EmailField(blank=True)
    address = models.TextField(); emergency_contact = models.CharField(max_length=20, blank=True)
    allergies = models.TextField(blank=True); medical_history = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True); updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f'{self.get_full_name()} ({self.patient_id})'
    def get_full_name(self): return f'{self.first_name} {self.last_name}'

class Appointment(models.Model):
    STATUS = [('scheduled','Scheduled'),('completed','Completed'),('cancelled','Cancelled'),('no_show','No show')]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Staff, on_delete=models.PROTECT, related_name='appointments')
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    appointment_date = models.DateField(); appointment_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS, default='scheduled')
    symptoms = models.TextField(); diagnosis = models.TextField(blank=True); notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ['appointment_date','appointment_time']

class Ward(models.Model):
    ward_number = models.CharField(max_length=20, unique=True); ward_type = models.CharField(max_length=30, default='general')
    total_beds = models.PositiveIntegerField(); available_beds = models.PositiveIntegerField(); floor = models.PositiveIntegerField()
    def __str__(self): return self.ward_number

class Admission(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='admissions'); ward = models.ForeignKey(Ward, on_delete=models.PROTECT); doctor = models.ForeignKey(Staff, on_delete=models.PROTECT)
    admission_date = models.DateTimeField(default=timezone.now); discharge_date = models.DateTimeField(null=True, blank=True); reason = models.TextField(); diagnosis = models.TextField(blank=True); is_discharged = models.BooleanField(default=False)

class Invoice(models.Model):
    STATUS = [('pending','Pending'),('paid','Paid'),('partial','Partial'),('overdue','Overdue')]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='invoices'); invoice_number = models.CharField(max_length=50, unique=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2); paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0); payment_status = models.CharField(max_length=20, choices=STATUS, default='pending'); due_date = models.DateField(); items = models.TextField(blank=True); issued_date = models.DateField(auto_now_add=True)

class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records'); doctor = models.ForeignKey(Staff, on_delete=models.PROTECT, related_name='medical_records'); record_date = models.DateField(auto_now_add=True); diagnosis = models.TextField(); treatment = models.TextField(); prescription = models.TextField(); notes = models.TextField(blank=True)

class Medicine(models.Model):
    name = models.CharField(max_length=200); category = models.CharField(max_length=100); price = models.DecimalField(max_digits=10, decimal_places=2); stock = models.PositiveIntegerField(default=0); expiry_date = models.DateField()
    def __str__(self): return self.name

class Prescription(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='prescriptions'); doctor = models.ForeignKey(Staff, on_delete=models.PROTECT); prescribed_date = models.DateField(auto_now_add=True); medicine = models.CharField(max_length=200); dosage = models.CharField(max_length=100); instructions = models.TextField(blank=True)
