from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User   # tumhara custom User model

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email', 'phone', 'password1', 'password2']

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
