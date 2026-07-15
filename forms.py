# accounts/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms

class UserRegisterForm(UserCreationForm):

    username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control shadow-none','placeholder':'Enter username'}))
    email = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control shadow-none','placeholder':'Enter email address'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control shadow-none','placeholder':'Enter password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control shadow-none','placeholder':'Enter confirme password'}))
    class Meta:
        model =User
        fields = ['username','email','password1','password2']