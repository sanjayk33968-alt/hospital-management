from django import forms
from .models import Patient, Appointment, Invoice, MedicalRecord, Staff, Ward, Prescription
class StyledModelForm(forms.ModelForm):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values(): field.widget.attrs['class']='input'
class PatientForm(StyledModelForm):
    class Meta: model=Patient; fields='__all__'; widgets={'date_of_birth':forms.DateInput(attrs={'type':'date'})}
class AppointmentForm(StyledModelForm):
    class Meta: model=Appointment; fields='__all__'; widgets={'appointment_date':forms.DateInput(attrs={'type':'date'}),'appointment_time':forms.TimeInput(attrs={'type':'time'})}
class InvoiceForm(StyledModelForm):
    class Meta: model=Invoice; fields='__all__'; widgets={'due_date':forms.DateInput(attrs={'type':'date'})}
class MedicalRecordForm(StyledModelForm):
    class Meta: model=MedicalRecord; fields='__all__'
class StaffForm(StyledModelForm):
    class Meta: model=Staff; fields='__all__'
class WardForm(StyledModelForm):
    class Meta: model=Ward; fields='__all__'
class PrescriptionForm(StyledModelForm):
    class Meta: model=Prescription; fields='__all__'

