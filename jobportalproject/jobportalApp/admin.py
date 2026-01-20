from django.contrib import admin
from .models import Job_User, AddJobModel, RecruiterProfileModel, SeekerProfileModel

# Register your models here.

class Job_User_Display(admin.ModelAdmin):
    list_display = ['FullName','username','UserType']


class Add_Job_list_Display(admin.ModelAdmin):
    list_display = ['JobTitle','Created_by','CompanyName']    

admin.site.register(AddJobModel, Add_Job_list_Display)
admin.site.register(Job_User, Job_User_Display)    
admin.site.register(RecruiterProfileModel)
admin.site.register(SeekerProfileModel)