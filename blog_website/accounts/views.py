from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect

from .forms import RegistrationForm, LoginForm


# Create your views here.
def register_view(request):
    #User Opens /register page(GET Request)
    if request.method == "GET":
        form = RegistrationForm()
        return render(request,"register.html",{"form":form})

    #User Opens form(POST request)
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        #Validate form input
        if form.is_valid():
            full_name = form.cleaned_data["full_name"]
            username = form.cleaned_data["username"]
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            name_parts = full_name.split(" ",1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ""

            #Hash Password & create User
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            user.save()

            messages.success(request, "Registration Successful. Please Login.")
            return redirect("login")

        return render(request,"register.html",{"form":form})

def login_view(request):
    if request.method == "GET":
        form = LoginForm()
        return render(request,"login.html",{"form":form})

    #step: POST request
    form = LoginForm(request.POST)

    #step: Validate form input
    if not form.is_valid():
        return render(request,"login.html",{"form":form})

    username = form.cleaned_data["username"]
    password = form.cleaned_data["password"]
    remember_me = form.cleaned_data["remember_me"]

    #step: Authenticate user
    user = authenticate(request,username=username,password=password)

    if user is None:
        #Authentication Failed
        messages.error(request,"Invalid username or password")
        return render(request,"login.html",{"form":form})

    #Authentication successful
    login(request,user)

    #Step: Remember me logic
    if not remember_me:
        request.session.set_expiry(0)
    else:
        request.session.set_expiry(1209600)

    #step: Redirect
    return redirect("dashboard")


@login_required
def dashboard(request):
    return render(request,"dashboard.html")

def logout_view(request):
    logout(request)
    return redirect("login")
