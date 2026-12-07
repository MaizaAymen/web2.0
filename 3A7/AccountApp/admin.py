from django.contrib import admin

from AccountApp.models import Patient
from AccountApp.models import Doctor
from AccountApp.models import Specialty
from AppointmentApp.models import Appointment

# Register your models here.

class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 1


@admin.register(Doctor)
class DoctorPerso(admin.ModelAdmin):
    inlines = [AppointmentInline]
    list_display = ('id', 'username', 'first_name', 'last_name', 'license_number', 'phone_number')
    list_filter = ('specialty',)
    search_fields = ('username', 'first_name', 'last_name', 'license_number')
    list_per_page = 5
    ordering = ('last_name',)
    filter_horizontal = ('specialty',)
    fieldsets = (
        ('Compte', {
            'fields': ('username', 'password', 'email')
        }),
        ('Informations', {
            'fields': ('first_name', 'last_name', 'phone_number')
        }),
        ('Profession', {
            'fields': ('license_number', 'specialty')
        }),
        ('planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientPerso(admin.ModelAdmin):
    inlines = [AppointmentInline]
    list_display = ('id', 'username', 'first_name', 'last_name', 'national_id', 'birth_date')
    list_filter = ('birth_date',)
    search_fields = ('username', 'first_name', 'last_name', 'national_id')
    list_per_page = 5
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {
            'fields': ('username', 'password', 'email')
        }),
        ('Informations', {
            'fields': ('first_name', 'last_name', 'phone_number', 'birth_date')
        }),
        ('Identité', {
            'fields': ('national_id',)
        }),
        ('planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


@admin.register(Specialty)
class SpecialtyPerso(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)
    fields = ('name', 'description', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
