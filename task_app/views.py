from django.shortcuts import render,redirect
from django.views.generic import View
from task_app.forms import TaskForm
from task_app.models import Task
from django.shortcuts import get_object_or_404

# Create your views here.

# Create View

class TaskAddView(View):

    def get(self,request):

        form = TaskForm()

        return render(request,"task_add.html",{"form":form})

    def post(self,request):

        print(request.POST)

        form = TaskForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            task = form.save(commit=False)

            task.user = request.user

            task.save()

        return render(request,"task_add.html",{"form":form})


# Read View

class TaskListView(View):

    def get(self,request):

        task = Task.objects.filter(user=request.user)

        return render(request,"task_list.html",{"task":task})


# Update View

class TaskUpdateView(View):

    def get(self, request, **kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(Task, id=id, user=request.user)

        form = TaskForm(instance=task)

        return render(request, "task_update.html", {"form": form})

    def post(self, request, **kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(Task, id=id, user=request.user)

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            form.save()

            return redirect("home")

        return render(request, "task_update.html", {"form": form})


# Delete View

class TaskDeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(Task, id=id , user=request.user)

        task.delete()

        return redirect("home")

    
# Complete view

class TaskCompleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(Task,id=id,user=request.user)

        task.status = 'Completed'

        task.save()

        return redirect("home")

