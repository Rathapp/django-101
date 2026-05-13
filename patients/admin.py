from django.contrib import admin
from .models import patients,doctor,appointment
# Register your models here.
admin.site.register(patients)
admin.site.register(doctor)
admin.site.register(appointment)
