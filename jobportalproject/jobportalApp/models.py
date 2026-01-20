from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class Job_User(AbstractUser):
    USER = [
        ('Recruiter', 'Recruiter'),
        ('Seeker', 'Seeker')
    ]
    FullName = models.CharField(max_length=100)
    Address = models.CharField(max_length=100)
    UserType = models.CharField(choices=USER, max_length=100)
    ProfileImage = models.ImageField(upload_to='static/img/')

class AddJobModel(models.Model):
    JobTitle = models.CharField(max_length=100)
    CompanyName = models.CharField(max_length=100)
    CompanyAddress = models.CharField(max_length=100)
    Designation = models.CharField(max_length=100)
    JobDescription = models.TextField()
    Salary = models.CharField(max_length=50)
    Experience = models.CharField(max_length=100)
    Deadline = models.CharField(max_length=50)
    Created_by = models.ForeignKey(Job_User, on_delete=models.CASCADE)

class RecruiterProfileModel(models.Model):
    myUser = models.OneToOneField(Job_User, on_delete=models.CASCADE, related_name='recruiter_profile')  
    CompanyName = models.CharField(max_length=100)
    CompanyAddress = models.CharField(max_length=100)
    def __str__(self):
        return self.myUser.username+"-"+self.myUser.UserType+"-"+self.CompanyName

class SeekerProfileModel(models.Model):
    myUser = models.OneToOneField(Job_User, on_delete=models.CASCADE, related_name='seeker_profile')  
    Skills = models.CharField(max_length=100)
    Work_Experience = models.CharField(max_length=100)

    def __str__(self):
        return self.myUser.username+"-"+self.myUser.UserType

