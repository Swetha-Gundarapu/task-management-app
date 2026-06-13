from django.shortcuts import render, redirect
from .models import Task

def home(request):
    tasks = Task.objects.all()
    return render(request, 'home.html', {'tasks': tasks})

def add_task(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']

        Task.objects.create(
            title=title,
            description=description
        )

        return redirect('/')

    return render(request, 'add_task.html')