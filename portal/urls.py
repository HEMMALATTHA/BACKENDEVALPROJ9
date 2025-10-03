from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail, name='job_detail'),
    path('jobs/<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/post-job/', views.post_job, name='post_job'),
    path('employer/jobs/<int:job_id>/applications/', views.applications_list, name='applications_list'),
    path('applications/<int:app_id>/shortlist/', views.shortlist_applicant, name='shortlist_applicant'),
    path('applications/<int:app_id>/schedule/', views.schedule_interview, name='schedule_interview'),
]
