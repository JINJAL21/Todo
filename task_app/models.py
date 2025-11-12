from django.db import models
from user_app.models import User

# Create your models here.

class Task(models.Model):

    priority_choices = [('High','High'),
                        ('Medium','Medium'),
                        ('Low','Low')]

    status_choices = [('Pending' , 'Pending'),
                      ('In Progress' , 'In Progress'),
                      ('Completed' , 'Completed')]


    user = models.ForeignKey(User,on_delete=models.CASCADE)

    title = models.CharField(max_length=90)

    description = models.CharField(max_length=100,blank=True)

    due_date = models.DateField(null=True,blank=True)

    priority = models.CharField(max_length=100,choices=priority_choices,default='Medium')

    status = models.CharField(max_length=100,choices=status_choices,default='Pending')

    created_date = models.DateTimeField(auto_now_add=True)

    updated_date = models.DateTimeField(auto_now=True)