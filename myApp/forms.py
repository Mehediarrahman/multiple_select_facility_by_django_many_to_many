from django import forms
from .models import Project, Skill


class ProjectForm(forms.ModelForm):
    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Project
        fields = ["title", "skills"]

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name']
