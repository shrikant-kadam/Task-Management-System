from django.urls import path
from .views import *

urlpatterns = [
    path('create/', create_task, name='create_task'),
    path('list/', list_tasks, name='list_tasks'),
    path('edit/<int:task_id>/', edit_task, name='edit_task'),       
    path('delete/<int:task_id>/', delete_task, name='delete_task'),
    path('filter/<str:status>/', filter_task_by_status, name='filter_task_by_status'),
]

