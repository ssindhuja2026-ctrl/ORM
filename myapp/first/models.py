from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    custid=models.IntegerField()
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    year=models.IntegerField()
    rating=models.FloatField()

class SwiggyAdmin(admin.ModelAdmin):
    list_display=('custid','name','price','year','rating')