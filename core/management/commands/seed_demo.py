from datetime import date, time, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Department, Staff, Patient, Appointment, Ward, Invoice, MedicalRecord, Medicine, Prescription

class Command(BaseCommand):
    help = "Create demo hospital data for screenshots and testing."

    def handle(self, *args, **options):
        admin, _ = User.objects.get_or_create(username="hospital_admin", defaults={"email": "admin@hospital.demo", "is_staff": True, "is_superuser": True})
        admin.is_staff = True
        admin.is_superuser = True
        admin.set_password("DemoPass123!")
        admin.save()
        departments = {}
        for name, code in [("Cardiology", "CARD"), ("General Medicine", "GEN"), ("Pediatrics", "PEDS")]:
            departments[code], _ = Department.objects.get_or_create(
                code=code, defaults={"name": name, "description": f"{name} department"}
            )

        doctors = [
            ("dr_anna", "Anna", "Sharma", "DOC-001", "Cardiology", "Cardiology"),
            ("dr_rahul", "Rahul", "Mehta", "DOC-002", "General Medicine", "General Medicine"),
            ("dr_priya", "Priya", "Nair", "DOC-003", "Pediatrics", "Pediatrics"),
        ]
        staff = {}
        for username, first, last, staff_id, specialization, department_name in doctors:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={"first_name": first, "last_name": last, "email": f"{username}@hospital.demo"},
            )
            user.first_name, user.last_name = first, last
            if created:
                user.set_password("DemoPass123!")
            user.save()
            department = departments[{"Cardiology": "CARD", "General Medicine": "GEN", "Pediatrics": "PEDS"}[department_name]]
            staff[username], _ = Staff.objects.get_or_create(
                staff_id=staff_id,
                defaults={"user": user, "staff_type": "doctor", "department": department, "phone": "9876543210", "specialization": specialization, "is_active": True},
            )

        receptionist, _ = User.objects.get_or_create(username="reception_demo", defaults={"first_name": "Maya", "last_name": "Patel"})
        receptionist.set_password("DemoPass123!")
        receptionist.save()
        Staff.objects.get_or_create(staff_id="REC-001", defaults={"user": receptionist, "staff_type": "receptionist", "department": departments["GEN"], "phone": "9876500001", "is_active": True})

        patients = []
        patient_data = [
            ("PAT-1001", "Aarav", "Kapoor", date(1988, 4, 12), "M", "O+", "9876501001", "Mild penicillin allergy"),
            ("PAT-1002", "Meera", "Iyer", date(1995, 9, 27), "F", "A+", "9876501002", ""),
            ("PAT-1003", "Kabir", "Singh", date(2012, 2, 8), "M", "B+", "9876501003", "Asthma"),
            ("PAT-1004", "Diya", "Reddy", date(1976, 11, 19), "F", "AB+", "9876501004", "Diabetes medication"),
            ("PAT-1005", "Vihaan", "Joshi", date(2001, 6, 3), "M", "A-", "9876501005", ""),
        ]
        for pid, first, last, dob, gender, blood, phone, allergies in patient_data:
            patient, _ = Patient.objects.get_or_create(
                patient_id=pid,
                defaults={"first_name": first, "last_name": last, "date_of_birth": dob, "gender": gender, "blood_group": blood, "phone": phone, "email": f"{pid.lower()}@demo.hospital", "address": "12 Health Avenue, Chennai", "emergency_contact": "9000000000", "allergies": allergies, "medical_history": "Demo record for internship presentation."},
            )
            patients.append(patient)

        ward_data = [("GEN-101", "general", 30, 18, 1), ("ICU-01", "icu", 10, 3, 2), ("PED-201", "pediatric", 20, 14, 2)]
        wards = []
        for number, kind, total, available, floor in ward_data:
            ward, _ = Ward.objects.get_or_create(ward_number=number, defaults={"ward_type": kind, "total_beds": total, "available_beds": available, "floor": floor})
            wards.append(ward)

        today = date.today()
        appts = [
            (patients[0], staff["dr_anna"], departments["CARD"], today, time(9, 30), "Follow-up cardiac consultation"),
            (patients[1], staff["dr_rahul"], departments["GEN"], today + timedelta(days=1), time(11, 0), "Routine health check"),
            (patients[2], staff["dr_priya"], departments["PEDS"], today + timedelta(days=2), time(14, 0), "Asthma review"),
        ]
        for patient, doctor, department, appt_date, appt_time, symptoms in appts:
            Appointment.objects.get_or_create(patient=patient, doctor=doctor, appointment_date=appt_date, appointment_time=appt_time, defaults={"department": department, "symptoms": symptoms, "status": "scheduled"})

        for index, patient in enumerate(patients[:3], start=1):
            Invoice.objects.get_or_create(invoice_number=f"INV-2026-{index:03d}", defaults={"patient": patient, "total_amount": 1500 + index * 500, "paid_amount": 500 if index == 2 else 0, "payment_status": "partial" if index == 2 else "pending", "due_date": today + timedelta(days=15), "items": "Consultation and diagnostic services"})

        medicines = [("Amoxicillin 500mg", "Antibiotic", 85, 12), ("Paracetamol 650mg", "Analgesic", 25, 80), ("Salbutamol Inhaler", "Respiratory", 220, 8)]
        for name, category, price, stock in medicines:
            Medicine.objects.get_or_create(name=name, defaults={"category": category, "price": price, "stock": stock, "expiry_date": today + timedelta(days=180)})

        MedicalRecord.objects.get_or_create(patient=patients[0], doctor=staff["dr_anna"], defaults={"diagnosis": "Hypertension follow-up", "treatment": "Continue prescribed medication", "prescription": "Amlodipine 5mg once daily", "notes": "Demo clinical note"})
        Prescription.objects.get_or_create(patient=patients[0], doctor=staff["dr_anna"], defaults={"medicine": "Amlodipine 5mg", "dosage": "5mg", "instructions": "Once daily after breakfast"})

        self.stdout.write(self.style.SUCCESS("Demo data created. Demo password for seeded users: DemoPass123!"))

