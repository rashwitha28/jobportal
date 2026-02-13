from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from jobapp.forms import applicantform, recruiterform, signupform
from django.contrib.auth.models import User

from jobapp.models import Applicant, Recruiter
# Create your views here.

@login_required
def home(request):
    return render(request, 'jobapp/home.html')

def signupview(request):
    form=signupform()
    if request.method=='POST':
        form=signupform(request.POST)
        user=form.save()
        user.set_password(user.password)
        user.save()
        return HttpResponseRedirect('/accounts/login/')
    return render(request, 'jobapp/register.html',{'form':form})

def applicant(request):
    form=applicantform()
    if request.method=='POST':
        form=applicantform(request.POST ,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/applilist/')
    return render(request, 'jobapp/appliform.html',{'form':form})

def recruiter(request):
    form=recruiterform()
    if request.method=='POST':
        form=recruiterform(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/recrulist/')
    return render(request, 'jobapp/recform.html',{'form':form})

def applilist(request):
    applicants=Applicant.objects.all()
    return render(request, 'jobapp/applicantdata.html',{'a':applicants})

def recrulist(request):
    jobsdata=Recruiter.objects.all()
    return render(request, 'jobapp/jobsdata.html',{'r':jobsdata})

def jobs1(request):
    jobsdata=Recruiter.objects.all()
    return render(request, 'jobapp/jobs1.html',{'r':jobsdata})