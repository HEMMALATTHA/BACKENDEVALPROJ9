from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Job, Application, Interview, Profile

class UserRegisterForm(UserCreationForm):
    ROLE_CHOICES = (('seeker','Job Seeker'), ('employer','Employer'))
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=ROLE_CHOICES)

    class Meta:
        model = User
        fields = ['username','email','password1','password2','role']

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title','description','location','last_date']

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['resume','cover_letter']

class InterviewForm(forms.ModelForm):
    scheduled_at = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))
    class Meta:
        model = Interview
        fields = ['scheduled_at','location','notes']
