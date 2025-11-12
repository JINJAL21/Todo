from django.shortcuts import render,redirect
from django.views.generic import View
from user_app.forms import RegistrationForm
from user_app.models import User
from django.contrib.auth import login,authenticate,logout
from task_app.models import Task

# Create your views here.

# Register View

class RegisterView(View):

    def get(self,request):

        form = RegistrationForm()

        return render(request,"signup.html",{"form":form})

    def post(self,request):

        print(request.POST)

        username = request.POST.get('username')

        first_name = request.POST.get('first_name')

        last_name = request.POST.get('last_name')

        password = request.POST.get('password')

        email = request.POST.get('email')

        User.objects.create_user(username=username,first_name=first_name,last_name=last_name,password=password,email=email)

        form = RegistrationForm()

        return redirect("signup")

# Login View

class LoginView(View):

    def get(self,request):

        return render(request,"signin.html")

    def post(self,request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)

        if user:

            login(request,user)

            return redirect("home")

        return render(request,"signin.html")


# Logout View

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("home")

    
# Homepage View

# class BaseView(View):

#     def get(self,request):

#         tasks = Task.objects.filter(user=request.user) 

#         return render(request,"home.html",{"tasks":tasks})

class BaseView(View):

    def get(self, request):

        if request.user.is_authenticated:

            tasks = Task.objects.filter(user=request.user)

            total_tasks = tasks.count()

            pending_tasks = tasks.filter(status='Pending').count()

            completed_tasks = tasks.filter(status='Completed').count()

            context = {
                "tasks": tasks,
                "total_tasks": total_tasks,
                "pending_tasks": pending_tasks,
                "completed_tasks": completed_tasks,
            }

            return render(request, "home.html", context)

        else:

            return render(request, "home.html")







