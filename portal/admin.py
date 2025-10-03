

# Register your models here.
from django.contrib import admin
from .models import Profile, Job, Application, Interview

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer', 'created_at')

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job','seeker','status','applied_at')

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ('application','scheduled_at','location')
