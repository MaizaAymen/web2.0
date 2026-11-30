from django.urls import path
from . import views
from django.conf import settings

urlpatterns = [
    path('home/<str:name>/', views.home, name='homePage'),
    path('doctors/<int:doctor_id>/', views.details, name='doctorDetails'),
    path('doctors/', views.listDcotorView, name='listdoctors'),
    path('add-doctor/', views.AddDoctorView.as_view(), name='add_doctor'),
]
