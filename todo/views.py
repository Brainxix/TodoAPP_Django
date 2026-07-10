from django.shortcuts import render,redirect,get_object_or_404
from .models import Tasks
from .forms import TaskForm



# Create your views here.
def home(request):
    all_tasks = Tasks.objects.all()
    task_title = "Task List"
    context = {
        "tasks": all_tasks,
        "task_title": task_title
    }
    return render(request, "home.html", context)

    # return HttpResponse(input("Enter your name"))
    
# def about(request):
#     name = "Hanson"
#     age = 10
#     country ="Nigerian"
#     context = {
#         "name": name,
#         "age": age,
#         "country": country,
#     }    
#     return render(request, 'about.html', context)

# def dashboard(request):
#     display = "All Tasks"
#     context = {
#         "display": display
#     }
#     return render(request, "dashboard.html", context)

def create(request):
    if request.method == "POST":
        
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")        
    else:
        form = TaskForm()
    return render(request, "create.html", {"form": form})

def edit_task(request, id):
    task = get_object_or_404(Tasks, id=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TaskForm(instance=task)

    return render(request, "edit.html", {"form": form})
    
def delete_task(request, id):
    task = get_object_or_404(Tasks, id=id)

    if request.method == "POST":
        task.delete()
        return redirect("home")

    return render(request, "delete.html", {"task": task})