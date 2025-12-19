from django.db import models

# Create your models here.

class School(models.Model):
    scname=models.CharField()
    sclocation=models.CharField()
    scprincipal=models.CharField()