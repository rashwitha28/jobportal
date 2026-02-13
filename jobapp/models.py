from django.db import models


# Create your models here.

class Applicant(models.Model):
    applicantname=models.CharField(max_length=100)
    applicantemail=models.EmailField()   
    applicantresume=models.FileField()
    jobrole=models.CharField(max_length=100)

    

class Recruiter(models.Model):
    jobrole=models.CharField(max_length=100)
    recruitername=models.CharField(max_length=100)
    companyemail=models.EmailField()   
    companyname=models.CharField(max_length=100)
    experience=models.IntegerField()
    salary=models.DecimalField(max_digits=10, decimal_places=2)
    jobdescription=models.TextField()
    
        