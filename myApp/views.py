from django.shortcuts import render, redirect
from .models import Skill, Project
from .forms import ProjectForm,SkillForm


def add_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("project_success")
    else:
        form = ProjectForm()

    return render(request, "add_project.html", {"form": form or 0})


def project_success(request):
    return render(request, "success.html")


def skillApp(request):

    if request.method == "POST":
        form = SkillForm(request.POST)
        print('form.name')
        if form.is_valid():
            form.save()
            return redirect("add_project")
    else:
        form = SkillForm()

    return render(request, "add_skills.html", {"form": form})

def project_list(request):
    projects = Project.objects.prefetch_related("skills")
    return render(request, "project_list.html", {"projects": projects})
