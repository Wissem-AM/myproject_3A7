from django.db import models
from django.contrib.auth.models import AbstractUser
<<<<<<< HEAD
from django.core.validators import MinLengthValidator
from django.core.validators import MaxLengthValidator
from django.core.validators import RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
class User(AbstractUser):
    pass
class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True ,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone_number = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    #specialities = models.ManyToManyField("AccountApp.Specialty", related_name='doctors')
    specialties = models.ManyToManyField('Specialty', related_name='doctors')
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"
   

number_validator =RegexValidator(r'^\d{8}$', message="Le numéro doit contenir exactement 8 chiffres.")

def validate_birth_date(v):
    if v >= timezone.localdate():
        raise ValidationError("La date de naissance doit être inférieure à la date d'aujourd'hui.")
class Patient(User): 
    national_id = models.CharField(max_length=8, unique=True,validators=[number_validator])
    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

class Specialty(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = "Specialty"
        verbose_name_plural = "Specialties"

    #doctors = models.ManyToManyField(Doctor, related_name='specialties') ///optional, since we already have the reverse relationship defined in the Doctor model
def __str__(self):
    return self.name
=======
from django.core.validators import MinLengthValidator,MaxLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
class Speciality(models.Model):
    name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name='Speciality'
        verbose_name_plural= 'Specialities'
   
# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    licence_number = models.CharField(max_length=6,unique=True,validators= [MinLengthValidator(6), MaxLengthValidator(6)])
    phone=models.CharField(max_length=8)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    #specialities=models.ManyToManyField("AccountApp.Speciality",)
    specialities=models.ManyToManyField(
            Speciality,
            related_name="doctors"
        )
    class Meta:
        verbose_name='Doctor'
        verbose_name_plural= 'Doctors'
number_validator=RegexValidator(
        regex= r'^\d{8}$',
        message="Le numéro est incorrecte , ne respecte pas le pattern 8 chiffres exacte"
    )
def validate_birth_date(v):
    if v>= timezone.localdate():
        raise ValidationError("la date de naissance doit être inférieur à la date d'aujourdhui")
    
class Patient(User):
    national_id=models.CharField(max_length=8,unique=True,validators=[number_validator])
    phone=models.CharField(max_length=8,validators= [number_validator])
    birth_date=models.DateField(validators= [validate_birth_date])
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name='Patient'
        verbose_name_plural= 'Patients'






        
>>>>>>> upstream/main
