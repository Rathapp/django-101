from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request,'patients/home.html')

def about(request):
    return render(request,'patients/about.html')

def register(request):
     persons = [{
                "name":"Ratha",
                "Sex":"Male",
                "age": 35
               },
               {
                "name":"Kanha",
                "Sex":"Female",
                "age": 23
               },
               {
                "name":"Bopha",
                "Sex":"Female",
                "age": 28
               }]
     return render(request,'patients/register.html',{"persons":persons})