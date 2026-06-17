from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Q
from .models import patients
from .form import patientForm

# Create your views here.
@login_required()
def home(request):
    return render(request,'patients/home.html')
@login_required()
def about(request):
    return render(request,'patients/about.html')

def UserLogin(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username=username,password=password)
        if  user is not None:
            login(request,user)
            messages.success(request,"Login Sucessful")
            return redirect("home")
        else:
            messages.error(request,"Invalid Username or password")
            return render(request,"patients/login.html") 
    return render(request,'patients/login.html')

def UserLogout(request):
    logout(request)
    return redirect("login")

@login_required()
def register(request):
     patient = patients.objects.all()
     return render(request,'patients/register.html',{"patients":patient}) 

@login_required()
def create_patient(request,id = None):
    pat= None
    if id:
        pat = get_object_or_404(patients,id=id)

    form = None

    if request.method == 'POST':
        form = patientForm(request.POST,request.FILES,instance=pat)
        if form.is_valid():
            form.save()
            return redirect('register')
    else:
        form = patientForm(instance = pat)

    return render(request,"patients/patient_create.html",{"form": form})
@login_required()
def deletpatient(request,id):

    patient = get_object_or_404(patients,id=id)
    patient.delete()
    return redirect('register')