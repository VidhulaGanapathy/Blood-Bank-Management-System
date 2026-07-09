from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .models import Donor
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import logout
from django.urls import reverse

# Create your views here.
def index(request):
    return render(request,"donors/index.html")

def donor_login(request):
    if request.method=="POST":
        username = request.POST["username"]
        password = request.POST["password"]

        try:
            donor = Donor.objects.get(username=username)

            if check_password(password, donor.password):
                return HttpResponseRedirect(reverse("Donors_index"))
            else:
                return render(request, "donors/login.html",{
                    "message":"Invalid password"
                })
        except Donor.DoesNotExist:
            return render(request, "donors/login.html",{
                "message":"Invalid username"
            })
    return render(request, "donors/login.html")


def donor_register(request):
    if request.method == "POST":
        Donor.objects.create(
            first_name = request.POST.get("first_name"),
            last_name = request.POST.get("last_name"),
            username = request.POST.get("username"),
            password = make_password(request.POST.get("password")),
            age = request.POST.get("age"),
            blood_group = request.POST.get("blood_group"),
            address = request.POST.get("address"),
            contact_no = request.POST.get("contact_no"),
        )
        return redirect("Donors_login")
    return render(request, "donors/register.html")

def donor_logout(request):
    logout(request)
    return render(request, "donors/login.html", {
        "message":"Logged out"
    })