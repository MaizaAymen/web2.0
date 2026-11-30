from django.contrib import admin

from AccountApp.models import Patient
from AccountApp.models import Doctor
from AccountApp.models import Specialty
from AppointmentApp.models import Appointment

# Register your models here.

class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPerso(admin.ModelAdmin):
    inlines = [AppointmentInline]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


# User est déjà enregistré dans AppointmentApp/admin.py (UserAdminPero)
admin.site.register(Patient)
admin.site.register(Doctor, DoctorPerso)
admin.site.register(Specialty)
