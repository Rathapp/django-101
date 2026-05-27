from django import forms
from .models import patients

class patientForm(forms.ModelForm):
    class Meta:
        model = patients
        fields = '__all__'

        widgets ={
            'name': forms.TextInput(attrs={'class': 'form-control' }),
            'sex': forms.Select(attrs={ 'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'dob':forms.DateInput(attrs={'class':'form-control',"type": "date"}),
            'place_of_birth': forms.TextInput(attrs={'class': 'form-control' }),
            'phone':forms.TextInput(attrs={'class': 'form-control' }),
            'profile': forms.FileInput(attrs={'class': 'form-control' }),
            'is_active': forms.CheckboxInput(attrs={ 'class': 'form-check-input' })
        }