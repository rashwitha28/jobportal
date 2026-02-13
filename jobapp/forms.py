from django import forms
from django.contrib.auth.models import User

from jobapp.models import Applicant, Recruiter

class signupform(forms.ModelForm):
    class Meta:
        model= User
        fields=['username','password','email', 'first_name', 'last_name' ]

class applicantform(forms.ModelForm):
    class Meta:
        model= Applicant
        fields="__all__"
        

class recruiterform(forms.ModelForm):
    class Meta:
        model= Recruiter
        fields="__all__"
        