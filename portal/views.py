from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, JobForm, ApplicationForm, InterviewForm
from .models import Profile, Job, Application, Interview
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth.models import User

def home(request):
    jobs = Job.objects.order_by('-created_at')[:10]
    return render(request, 'portal/home.html', {'jobs': jobs})

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            role = form.cleaned_data.pop('role')
            user = form.save(commit=False)
            user.email = form.cleaned_data.get('email')
            user.save()
            # create profile
            profile = Profile.objects.create(user=user, role=role)
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'portal/register.html', {'form': form})

from django.contrib.auth.forms import AuthenticationForm
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'portal/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def post_job(request):
    profile = get_object_or_404(Profile, user=request.user)
    if profile.role != 'employer':
        messages.error(request, "Only employers can post jobs.")
        return redirect('home')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = profile
            job.save()
            messages.success(request, "Job posted.")
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'portal/post_job.html', {'form': form})

def job_list(request):
    jobs = Job.objects.order_by('-created_at')
    query = request.GET.get('q')
    if query:
        jobs = jobs.filter(title__icontains=query) | jobs.filter(description__icontains=query)
    return render(request, 'portal/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'portal/job_detail.html', {'job': job})

@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    profile = get_object_or_404(Profile, user=request.user)
    if profile.role != 'seeker':
        messages.error(request, "Only job seekers can apply.")
        return redirect('job_detail', pk=pk)

    # prevent multiple applications from same seeker for same job
    existing = Application.objects.filter(job=job, seeker=profile).first()
    if existing:
        messages.info(request, "You already applied to this job.")
        return redirect('job_detail', pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.job = job
            app.seeker = profile
            app.save()
            messages.success(request, "Application submitted.")
            return redirect('job_detail', pk=pk)
    else:
        form = ApplicationForm()
    return render(request, 'portal/apply.html', {'form': form, 'job': job})

@login_required
def employer_dashboard(request):
    profile = get_object_or_404(Profile, user=request.user)
    if profile.role != 'employer':
        messages.error(request, "Only employers can access dashboard.")
        return redirect('home')
    jobs = Job.objects.filter(employer=profile).order_by('-created_at')
    return render(request, 'portal/employer_dashboard.html', {'jobs': jobs})

@login_required
def applications_list(request, job_id):
    profile = get_object_or_404(Profile, user=request.user)
    job = get_object_or_404(Job, id=job_id, employer=profile)
    applications = Application.objects.filter(job=job).order_by('-applied_at')
    return render(request, 'portal/applications_list.html', {'applications': applications, 'job': job})

@login_required
def shortlist_applicant(request, app_id):
    profile = get_object_or_404(Profile, user=request.user)
    app = get_object_or_404(Application, id=app_id)
    if profile.role != 'employer' or app.job.employer != profile:
        messages.error(request, "Not authorized.")
        return redirect('home')
    app.status = 'shortlisted'
    app.save()
    messages.success(request, "Applicant shortlisted.")
    return redirect('applications_list', job_id=app.job.id)

@login_required
def schedule_interview(request, app_id):
    profile = get_object_or_404(Profile, user=request.user)
    app = get_object_or_404(Application, id=app_id)
    if profile.role != 'employer' or app.job.employer != profile:
        messages.error(request, "Not authorized.")
        return redirect('home')
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.application = app
            interview.save()
            app.status = 'interview_scheduled'
            app.save()
            messages.success(request, "Interview scheduled.")
            return redirect('applications_list', job_id=app.job.id)
    else:
        form = InterviewForm()
    return render(request, 'portal/interview_form.html', {'form': form, 'application': app})
