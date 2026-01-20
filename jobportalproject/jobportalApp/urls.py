from django.contrib import admin
from django.urls import path
from .import views

# Urls Creating here: 

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('', views.signin_page, name='signin_page'),
    path('sign_up/', views.signup_page, name='signup_page'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('add_job/', views.add_job, name='add_job'),
    path('applied/', views.applied_job, name='applied_job'),
    path('job_list/', views.job_list, name='job_list'),
    path('logout/', views.logout_page, name='logout_page'),
    path('edit/<str:edit_id>', views.edit_job, name='edit_job'),
    path('update/', views.update_job, name='update_job'),
    path('delete/<delete_id>', views.delete_job, name='delete_job'),
    path('view/<str:view_id>', views.view_job, name='view_job'),
]
