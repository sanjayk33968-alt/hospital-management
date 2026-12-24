from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q, Sum, Count
from django.shortcuts import get_object_or_404, redirect, render
from .forms import *
from .models import *

@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {'stats': {'patients': Patient.objects.count(), 'appointments': Appointment.objects.filter(status='scheduled').count(), 'staff': Staff.objects.filter(is_active=True).count(), 'revenue': Invoice.objects.filter(payment_status='paid').aggregate(v=Sum('paid_amount'))['v'] or 0}, 'upcoming': Appointment.objects.select_related('patient','doctor','department').filter(status='scheduled')[:6], 'low_stock': Medicine.objects.filter(stock__lt=10)[:4]})

def register(request):
    if request.user.is_authenticated: return redirect('dashboard')
    form = UserCreationForm(request.POST or None)
    if form.is_valid(): login(request, form.save()); return redirect('dashboard')
    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def patient_list(request):
    q = request.GET.get('q','').strip(); patients = Patient.objects.all()
    if q: patients = patients.filter(Q(first_name__icontains=q)|Q(last_name__icontains=q)|Q(patient_id__icontains=q)|Q(phone__icontains=q))
    return render(request, 'patients.html', {'patients': patients, 'q': q})
@login_required
def patient_create(request):
    form=PatientForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Patient registered successfully.'); return redirect('patients')
    return render(request,'form.html',{'form':form,'title':'Register patient','back':'patients'})
@login_required
def patient_detail(request,pk): return render(request,'patient_detail.html',{'patient':get_object_or_404(Patient,pk=pk)})
@login_required
def appointments(request): return render(request,'appointments.html',{'appointments':Appointment.objects.select_related('patient','doctor','department').all()})
@login_required
def appointment_create(request):
    form=AppointmentForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Appointment scheduled.'); return redirect('appointments')
    return render(request,'form.html',{'form':form,'title':'Schedule appointment','back':'appointments'})
@login_required
def appointment_status(request,pk,status):
    a=get_object_or_404(Appointment,pk=pk); a.status=status; a.save(update_fields=['status']); return redirect('appointments')
@login_required
def billing(request): return render(request,'billing.html',{'invoices':Invoice.objects.select_related('patient').all(),'total':Invoice.objects.aggregate(v=Sum('total_amount'))['v'] or 0})
@login_required
def invoice_create(request):
    form=InvoiceForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Invoice created.'); return redirect('billing')
    return render(request,'form.html',{'form':form,'title':'Create invoice','back':'billing'})
@login_required
def staff_list(request): return render(request,'staff.html',{'staff':Staff.objects.select_related('department','user').all()})
@login_required
def staff_create(request):
    form=StaffForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Staff profile added.'); return redirect('staff')
    return render(request,'form.html',{'form':form,'title':'Add staff member','back':'staff'})
@login_required
def ward_list(request): return render(request,'wards.html',{'wards':Ward.objects.all()})
@login_required
def ward_create(request):
    form=WardForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect('wards')
    return render(request,'form.html',{'form':form,'title':'Add ward','back':'wards'})
@login_required
def record_create(request):
    form=MedicalRecordForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Medical record saved.'); return redirect('patients')
    return render(request,'form.html',{'form':form,'title':'Add medical record','back':'patients'})
@login_required
def prescription_create(request):
    form=PrescriptionForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,'Prescription saved.'); return redirect('patients')
    return render(request,'form.html',{'form':form,'title':'Add prescription','back':'patients'})
@login_required
def reports(request):
    return render(request,'reports.html',{'monthly': Appointment.objects.values('status').annotate(total=Count('id')), 'records': MedicalRecord.objects.count(), 'prescriptions': Prescription.objects.count(), 'admissions': Admission.objects.filter(is_discharged=False).count()})

