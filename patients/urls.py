from django.urls import path
from . import views

urlpatterns = [
    path("",views.index, name="Patients_index"),
    path("login", views.patient_login,name="Patients_login"),
    path("register", views.patient_register, name="Patients_register"),
    path("logout", views.patient_logout, name="Patients_logout"),
    path("make_request", views.patient_make_request, name="Patients_make_request"),
    path("request_made", views.patient_request_made, name="Patients_request_made"),
]


