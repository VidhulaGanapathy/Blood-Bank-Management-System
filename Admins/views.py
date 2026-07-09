from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def index(request):
    if not request.user.is_authenticated:
        return HttpResponseRedirect(reverse("Admins_login"))
    return render(request, "Admins/index.html")

def Admin_login(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]

        Admin = authenticate(request, username=username, password=password)
        if Admin is not None:
            login(request, Admin)
            return HttpResponseRedirect(reverse("Admins_index"))
        else:
            return render(request, "Admins/login.html",{
                "message":"Invalid credentials"
            })
    return render(request, "Admins/login.html")

def Admin_logout(request):
    logout(request)
    return render(request, "Admins/login.html", {
        "message":"Logged out."
    })
