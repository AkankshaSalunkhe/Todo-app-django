from django.shortcuts import render, redirect
from django.http import HttpResponse
from todoapp.models import Task
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from todoapp.models import MyModel
from django.contrib import messages
 

def home (request):
    tasks = Task.objects.filter(is_completed = False).order_by('updated_at')
    
    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        'task' : tasks,
        'completed_tasks' : completed_tasks,
    }
    return render(request, 'home.html', context)

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login Successfully!")
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def dashboard_view(request):
    tasks = Task.objects.filter(is_completed = False).order_by('updated_at')
    
    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        'task' : tasks,
        'completed_tasks' : completed_tasks,
    }
    return render(request, 'dashboard.html', context)