from django.forms import ModelForm
from django import forms
from app1.models import Patient,Doctor,Appointment,User
from django.contrib.auth.forms import UserCreationForm


class PatientForm(ModelForm):
    class Meta:
        model  = Patient
        fields = '__all__'

class DoctonForm(ModelForm):
    class Meta:
        model = Doctor
        fields = '__all__'

class AppointmentForm(ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'

class RegistrationForm(UserCreationForm):
    email =forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
        
