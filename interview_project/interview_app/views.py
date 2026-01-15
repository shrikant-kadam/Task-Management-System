from django.shortcuts import render
from django.http import HttpResponse
from .models import Task
template_dir = 'interview_app/templates/'

# Create your views here.

def create_task(request):
    task = Task.objects.create(
        title="Sample Task 1",
        description="This is a sample task description.",
        due_date="2024-12-31",
        status="Pending"
    )
    return HttpResponse(f"Task '{task.title}' created successfully!")

def list_tasks(request):
    tasks = Task.objects.all()
    return render(request, 'list_tasks.html', {'tasks': tasks})

def edit_task(request, task_id):
    task = Task.objects.get(id=task_id)
    return HttpResponse(f"Edit Task: {task.title}")

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return HttpResponse(f"Task '{task.title}' deleted successfully!")

def filter_task_by_status(request, status):
    tasks = Task.objects.filter(status=status)
    return render(request, 'list_tasks.html', {'tasks': tasks})