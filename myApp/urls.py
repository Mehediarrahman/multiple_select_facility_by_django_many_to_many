from django.urls import path
from . import views

urlpatterns = [
    path("addProject/", views.add_project, name="add_project"),
    path("success/", views.project_success, name="project_success"),
    path("list/", views.project_list, name="project_list"),

    path("", views.skillApp, name="addskill"),
]
