from django.contrib import admin
from .models import Appointment

# Register your models here.
@admin.register(Appointment)
#admin.site.register(Appointment)
@admin.action(description='Confirmer les rendez-vous sélectionnés')
def configure_appointment_admin(admin_class,queryset):
     queryset.update(status='CONFIRMED')
class AppointmentAdmin(admin.ModelAdmin):
 
    list_display = ('id', 'doctor', 'patient', 'appointment_date', 'status')
    list_filter = ('status', 'appointment_date')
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
    