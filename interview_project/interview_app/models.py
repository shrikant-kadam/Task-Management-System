from django.db import models

# Create your models here.


# Create a task (title, description, due date, status).

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.title