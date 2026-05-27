from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.db.models import Q
from .models import patients
from .form import patientForm

# Create your views here.
def home(request):
    return render(request,'patients/home.html')

def about(request):
    return render(request,'patients/about.html')

def register(request):
     patient = patients.objects.all()
     return render(request,'patients/register.html',{"patients":patient}) 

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

def deletpatient(request,id):

    patient = get_object_or_404(patients,id=id)
    patient.delete()
    return redirect('register')