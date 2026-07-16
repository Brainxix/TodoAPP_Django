from django.shortcuts import render,redirect,get_object_or_404
from .models import Profile
from .models import Tasks

from .forms import TaskForm,RegisterForm,ProfileForm

from django.contrib.auth.forms import AuthenticationForm

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from django.contrib.auth import login, logout

from .forms import LoginForm
from django.contrib.auth.models import User

from django.db.models import Count


# Create your views here.
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful')
            return redirect('login_view')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form':form})

def login_view(request):
    if request.method=='POST':
        form = LoginForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form':form})
        
        
def logout_view(request):
    logout(request)
    return redirect('login_view')

@login_required
def home(request):
    all_tasks = Tasks.objects.filter(user=request.user)
    task_title = "Task List"
    context = {
        "tasks": all_tasks,
        "task_title": task_title
    }
    return render(request, "home.html", context)

@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(user=request.user)

    tasks = Tasks.objects.filter(user=request.user)

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    pending_tasks = tasks.filter(completed=False).count()

    completion_rate = (
        round((completed_tasks / total_tasks) * 100)
        if total_tasks else 0
    )

    recent_tasks = tasks.order_by("-created_at")[:5]

    profile_completion = 0

    if request.user.email:
        profile_completion += 40

    if profile.bio:
        profile_completion += 30

    if getattr(profile, "image", None):
        profile_completion += 30

    context = {
        "profile": profile,
        "created": created,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "completion_rate": completion_rate,
        "recent_tasks": recent_tasks,
        "profile_completion": profile_completion,
    }

    return render(request, "profile.html", context)

@login_required
def edit_profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST,request.FILES,  instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, "Bio updated successfully.")
            return redirect("profile_view")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "edit_profile.html", {
        "profile": profile,
        "created": created,
        "form": form,
    })
        
  

def create(request):
    if request.method == "POST":
        
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect("home")        
    else:
        form = TaskForm()
    return render(request, "create.html", {"form": form})

def edit_task(request, id):
    task = get_object_or_404(Tasks, id=id,user=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TaskForm(instance=task)

    return render(request, "edit.html", {"form": form})
    
def delete_task(request, id):
    task = get_object_or_404(Tasks, id=id, user=request.user)

    if request.method == "POST":
        task.delete()
        return redirect("home")

    return render(request, "delete.html", {"task": task})

