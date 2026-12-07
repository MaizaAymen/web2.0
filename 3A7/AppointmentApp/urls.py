from django.urls import path
from . import views
from django.conf import settings
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('home/<str:name>/', views.home, name='homePage'),
    path('doctors/<int:doctor_id>/', views.details, name='doctorDetails'),
    path('doctors/', views.listDcotorView, name='listdoctors'),
    path('add-doctor/', views.AddDoctorView.as_view(), name='add_doctor'),
    path('patients/', views.listPATIENTS, name='listpatients'),
    path('patients/<int:patient_id>/rendezvous/', views.mesrendezvous.as_view(), name='mesrendezvous'),
    path('rendezvous/<int:pk>/update/', views.updateRendezvousView.as_view(), name='update_rendezvous'),
    path('rendezvous/<int:pk>/delete/', views.deleteappointmentView.as_view(), name='delete_appointment'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
