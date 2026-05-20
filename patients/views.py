from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from .models import patients

# Create your views here.
def home(request):
    return render(request,'patients/home.html')

def about(request):
    return render(request,'patients/about.html')

def register(request):
     patient = patients.objects.filter(age__gt=23)
    
     return render(request,'patients/register.html',{"patients":patient}) 