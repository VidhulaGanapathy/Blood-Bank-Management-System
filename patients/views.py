from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse
from .models import Patient, BloodRequest
from django.contrib.auth.hashers import make_password,check_password
from .forms import BloodRequestForm
from django.views.decorators.cache import never_cache


def index(request):
    return render(request, "patients/index.html")


def patient_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        try:
            patient = Patient.objects.get(username=username)

            if check_password(password, patient.password):
                request.session['patient_id'] = patient.id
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

# @never_cache
def patient_make_request(request):
    
    patient_id=request.session.get('patient_id')
    if not patient_id:
        return redirect('Patients_login')
    
    patient = Patient.objects.get(id=patient_id)

    if request.method=='POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            new_request = form.save(commit=False)
            new_request.patient = patient
            new_request.patient_name = f"{patient.first_name} {patient.last_name}"
            new_request.save()
            return redirect('Patients_request_made')
    else:
        form = BloodRequestForm()


    return render(request, 'patients/make_request.html',{
        'form':form,
        'patient' : patient,
    })

def patient_request_made(request):
    patient_id = request.session.get('patient_id')
    if not patient_id:
        return redirect('Patients_login')
    
    patient = Patient.objects.get(id=patient_id)
    requests = BloodRequest.objects.filter(patient=patient).order_by('-created_at')
    return render (request, 'patients/request_made.html',{
        'requests':requests
    })

