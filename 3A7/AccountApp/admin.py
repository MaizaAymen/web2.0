from django.contrib import admin

from AccountApp.models import User
from AccountApp.models import Patient
from AccountApp.models import Doctor
from AccountApp.models import Specialty
from AppointmentApp.models import Appointment

# Register your models here.

class AppointmentInline(admin.StackedInline):
    model = Appointment
class DoctorPerso(admin.StackedInline):
    inline = [AppointmentInline,]
admin.site.register(User)
admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Specialty)
