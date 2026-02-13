from django.contrib import admin

from jobapp.models import Applicant, Recruiter

# Register your models here.
class applicantadmin(admin.ModelAdmin):
    list_display=['applicantname', 'applicantemail', 'applicantresume']

admin.site.register(Applicant, applicantadmin)      

class recruiteradmin(admin.ModelAdmin):
    list_display=['jobrole', 'recruitername', 'companyemail', 'companyname', 'experience', 'salary', 'jobdescription']

admin.site.register(Recruiter, recruiteradmin)