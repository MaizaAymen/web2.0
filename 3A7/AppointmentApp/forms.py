

from django import forms

from AppointmentApp.models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'reason', 'appointment_date', 'duration_minutes', 'status']
        labels = {
            'appointment_date': 'Appointment Date',
            'duration_minutes': 'Duration (minutes)',
            'status': 'Status',
            'reason': 'Reason for Appointment',
        }
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
            'reason': forms.Textarea(attrs={'rows': 3}), 
        }
        #where to put the class appointment-form in the form to make it look good and centered in the page 