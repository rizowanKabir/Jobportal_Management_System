from django.shortcuts import render,redirect
from jobportalApp.models import Job_User, AddJobModel, RecruiterProfileModel, SeekerProfileModel
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.

def signup_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        address = request.POST.get('address')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        usertype = request.POST.get('usertype')
        profile = request.FILES.get('profile')

        exist_user = Job_User.objects.filter(username=username).exists()
        if exist_user:
            messages.warning(request,'User Already Exist')
            return redirect('signup_page')

        if password == confirmpassword:
            user = Job_User.objects.create_user(username=username, password=password)
            user.FullName = fullname
            user.email = email
            user.Address = address
            user.UserType = usertype
            user.ProfileImage = profile
            if usertype=='Recruiter':
                RecruiterProfileModel.objects.create(myUser=user)
            else:
                SeekerProfileModel.objects.create(myUser=user)   

            user.save()
            messages.success(request,'Successfully account created')
            return redirect('signin_page')
        else:
            messages.warning(request, 'password & confirm password not matched')
            return redirect('signup_page')
        
    return render(request, 'sign_up.html')


def signin_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Username & password not matched')
            return redirect('signin_page')

    return render(request, 'sign_in.html')
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def profile(request):
    current_user = request.user
    profile_data = Job_User.objects.get(username = current_user)
    data_dict = {
        'profile_data':profile_data,
    }
    return render(request, 'Seeker/profile.html',data_dict)

@login_required
def add_job(request):
    if request.method == 'POST':
        JobTitle = request.POST.get('JobTitle')
        CompanyName = request.POST.get('CompanyName')
        CompanyAddress = request.POST.get('CompanyAddress')
        Designation = request.POST.get('Designation')
        JobDescription = request.POST.get('JobDescription')
        Salary = request.POST.get('Salary')
        Experience = request.POST.get('Experience')
        Deadline = request.POST.get('Deadline')
        current_user = request.user
        add_job_data = AddJobModel(
            JobTitle = JobTitle,
            CompanyName = CompanyName,
            CompanyAddress = CompanyAddress,
            Designation = Designation,
            JobDescription = JobDescription,
            Salary = Salary,
            Experience = Experience,
            Deadline = Deadline,
            Created_by = current_user,
        )
        add_job_data.save()
        return redirect('job_list')
        
    return render(request, 'Recuiter/add_job.html')
@login_required
def job_list(request):
    current_user = request.user
    current_usertype = request.user.UserType
    if current_usertype == 'Recruiter':
        job_data = AddJobModel.objects.filter(Created_by=current_user)
    else:
        job_data = AddJobModel.objects.all()

    
    job_dict = {
        'job_data':job_data,
    }

    return render(request, 'job_list.html', job_dict)

def applied_job(request):
    return render(request, 'Seeker/applied_job.html')

def logout_page(request):
    logout(request)
    return redirect('signin_page')

@login_required
def edit_job(request, edit_id):
    edit_data = AddJobModel.objects.get(id=edit_id)
    data_dict = {
        'edit_data':edit_data
    }
    return render(request, 'Recuiter/edit_job.html', data_dict)

def update_job(request):
    if request.method == 'POST':
        Jobid = request.POST.get('Jobid')
        JobTitle = request.POST.get('JobTitle')
        CompanyName = request.POST.get('CompanyName')
        CompanyAddress = request.POST.get('CompanyAddress')
        Designation = request.POST.get('Designation')
        JobDescription = request.POST.get('JobDescription')
        Salary = request.POST.get('Salary')
        Experience = request.POST.get('Experience')
        Deadline = request.POST.get('Deadline')

        current_user = request.user
        update_job_data = AddJobModel(
            id = Jobid,
            JobTitle = JobTitle,
            CompanyName = CompanyName,
            CompanyAddress = CompanyAddress,
            Designation = Designation,
            JobDescription = JobDescription,
            Salary = Salary,
            Experience = Experience,
            Deadline = Deadline,
            Created_by = current_user,
        )
        update_job_data.save()
        return redirect('job_list')
    

def delete_job(request,delete_id):
    delete_data = AddJobModel.objects.get(id=delete_id)
    delete_data.delete()
    return redirect('job_list')  

def view_job(request,view_id):
    view_job_data = AddJobModel.objects.get(id=view_id)
    view_dict = {
        'view_job_data':view_job_data
    }
    return render(request, 'view_job.html', view_dict)  

