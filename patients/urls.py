from django.urls import path
from . import views

urlpatterns = [
    path("",views.index, name="Patients_index"),
    path("login", views.patient_login,name="Patients_login"),
    path("register", views.patient_register, name="Patients_register")
]