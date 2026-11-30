from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView

from AccountApp.models import Doctor
# Create your views here.

def home(request,name):
    return HttpResponse(f"Welcome to the Appointment App, {name}!")
def listdoctors(request):
    list=Doctor.objects.all()
    return render(request, 'account/list.html', {'doctors': list})

def listDcotorView(request):
    list=Doctor.objects.all()
    template_name = 'account/list.html'
    context = {'doctors': list}
    return render(request, template_name, context)

class AddDoctorView(CreateView):
    model = Doctor
    fields = ['username', 'email', 'first_name', 'last_name',
              'license_number', 'phone_number', 'specialty']
    template_name = 'account/add_doctor.html'
    success_url = reverse_lazy('listdoctors')

def details(request, doctor_id):
    doctor = Doctor.objects.get(id=doctor_id)
    liste = doctor.appointments.all()
    return render(request, 'account/details.html', {'doctor': doctor, 'appointments': liste})