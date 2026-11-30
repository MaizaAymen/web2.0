from datetime import timedelta

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AccountApp.models import User
from .models import Appointment
from django.utils import timezone

# Register your models here.
@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Information', {'fields': ('email', 'first_name', 'last_name')}),
    )


class dateappointmentfilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'date'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('week', 'This Week'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gte=today)
        elif self.value() == 'week':
            start =today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)  # lundi -> dimanche (range est inclusif)
            return queryset.filter(appointment_date__date__range=(start, end))
        
        return queryset

@admin.action(description='Confirmer les rendez-vous sélectionnés')
def configure_appointment_admin(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [configure_appointment_admin]
    list_display = ('id', 'doctor', 'patient', 'appointment_date', 'status')
    list_filter = ('status', dateappointmentfilter)
    search_fields = ('doctor__username', 'patient__username', 'reason')
    list_per_page = 2
    ordering = ('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status')
        }),
        ('date + duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('patient/doctors', {
            'fields': ('doctor', 'patient') 
        }),
            ('planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    