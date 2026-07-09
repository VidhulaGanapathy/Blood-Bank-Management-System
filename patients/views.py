from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse
from .models import Patient
from django.contrib.auth.hashers import make_password,check_password


def index(request):
    return render(request, "patients/index.html")


def patient_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        try:
            patient = Patient.objects.get(username=username)

            if check_password(password, patient.password):
                return HttpResponseRedirect(reverse("Patients_index"))
            else:
                return render(request, "patients/login.html", {
                    "message":"Invalid password"
                })
            
        except Patient.DoesNotExist:
            return render(request,"patients/login.html",{
                "message":"Invalid username"
            })

    return render(request, "patients/login.html")


def patient_register(request):
    if request.method == "POST":
        Patient.objects.create(
            first_name = request.POST.get("first_name"),
            last_name = request.POST.get("last_name"),
            username = request.POST.get("username"),
            password = make_password(request.POST.get("password")),
            age = request.POST.get("age"),
            blood_group = request.POST.get("blood_group"),
            disease = request.POST.get("disease"),
            doctor_name = request.POST.get("doctor_name"),
            address = request.POST.get("address"),
            contact_no = request.POST.get("contact_no"),
        )
        return redirect("Patients_login")
    
    return render(request, "patients/register.html")

def patient_logout(request):
    logout(request)
    return render(request, "patients/login.html",{
        "message":"Logged out."
    })
# Create your views here.

