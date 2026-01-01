from django.db import models


class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    skills = models.ManyToManyField(Skill, related_name="projects", blank=True)

    def __str__(self):
        return self.title
