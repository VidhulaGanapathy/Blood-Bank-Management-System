from django.urls import path
from . import views

urlpatterns =[
    path("",views.index,name="Donors_index"),
    path("login",views.donor_login,name="Donors_login"),
    path("register", views.donor_register, name="Donors_register"),
    path("logout", views.donor_logout, name="Donors_logout")
]