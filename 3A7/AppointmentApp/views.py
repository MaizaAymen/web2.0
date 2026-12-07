from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AccountApp.models import Doctor, Patient
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
# Create your views here.

def home(request,name):
    return HttpResponse(f"Welcome to the Appointment App, {name}!")
def listdoctors(request):
    list=Doctor.objects.all()
    return render(request, 'account/list.html', {'doctors': list})

def listPATIENTS(request):
    list=Patient.objects.all()
    return render(request, 'account/list_patient.html', {'patients': list})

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


class mesrendezvous(ListView):
    model = Appointment
    template_name = 'account/mesrendezvous.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        return Appointment.objects.filter(patient=self.patient)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class updateRendezvousView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'account/update.html'
    def get_success_url(self):
        return reverse_lazy('mesrendezvous', args=[self.object.patient.id])

class deleteappointmentView(DeleteView):
    model = Appointment
    fields = []
    template_name = 'account/delete.html'

    def get_success_url(self):
        return reverse_lazy('mesrendezvous', args=[self.object.patient.id])