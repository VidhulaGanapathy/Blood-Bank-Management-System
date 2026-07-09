from django.urls import path
from . import views

urlpatterns = [
    path("",views.index,name="Admins_index"),
    path("login", views.Admin_login, name="Admins_login"),
    path("logout", views.Admin_logout, name="Admins_logout")
]