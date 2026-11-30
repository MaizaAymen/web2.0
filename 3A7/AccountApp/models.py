from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd'hui."
        )


class User(AbstractUser):
    pass


class Doctor(User):
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    phone_number = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialty = models.ManyToManyField('Specialty', related_name='doctors')


class Patient(User):
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(regex=r'^\d{8}$', message='National ID must be exactly 8 digits.')],
    )
    phone_number = models.CharField(max_length=8)
    birth_date = models.DateField(validators=[validate_past_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Specialty(models.Model):
    class Meta:
        verbose_name = "Specialty"
        verbose_name_plural = "Specialties"

    name = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
