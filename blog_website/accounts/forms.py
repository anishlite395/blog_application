import re
from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.forms import PasswordInput


class RegistrationForm(forms.Form):
    full_name = forms.CharField(max_length=150)
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_password(self):
        password = self.cleaned_data.get("password")

        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters.")

        if not re.search(r"[A-Z]",password):
            raise ValidationError("Password must have an uppercase Character")

        if not re.search(r"[0-9]",password):
            raise ValidationError("Password must contain a number.")

        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise ValidationError("Passwords do not match")

        return cleaned_data

    def clean_username(self):
        username = self.cleaned_data.get("username")

        if User.objects.filter(username=username).exists():
            raise ValidationError("Username already exists.")

        return username

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            raise ValidationError("Email Already exists.")

        return email

class LoginForm(forms.Form):
    username = forms.CharField(label="Username or Email",max_length=150)
    password = forms.CharField(widget=PasswordInput)
    remember_me = forms.BooleanField(required=False)


