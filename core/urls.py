from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
path('login/',auth_views.LoginView.as_view(template_name='registration/login.html'),name='login'),path('logout/',auth_views.LogoutView.as_view(),name='logout'),path('register/',views.register,name='register'),path('',views.dashboard,name='dashboard'),
path('patients/',views.patient_list,name='patients'),path('patients/new/',views.patient_create,name='patient_create'),path('patients/<int:pk>/',views.patient_detail,name='patient_detail'),
path('appointments/',views.appointments,name='appointments'),path('appointments/new/',views.appointment_create,name='appointment_create'),path('appointments/<int:pk>/status/<str:status>/',views.appointment_status,name='appointment_status'),
path('billing/',views.billing,name='billing'),path('billing/new/',views.invoice_create,name='invoice_create'),path('staff/',views.staff_list,name='staff'),path('staff/new/',views.staff_create,name='staff_create'),
path('wards/',views.ward_list,name='wards'),path('wards/new/',views.ward_create,name='ward_create'),path('records/new/',views.record_create,name='record_create'),path('prescriptions/new/',views.prescription_create,name='prescription_create'),path('reports/',views.reports,name='reports'),
]
