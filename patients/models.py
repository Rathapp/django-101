from django.db import models

# Create your models here.
class patients(models.Model):
    
    name = models.CharField(max_length=100,null=True,blank=True)
    age = models.IntegerField(null=False,blank=False)
    sex = models.CharField(max_length=10,null=False,blank=False,choices=(('Female','Female'),('Male','Male')))
    phone =models.CharField(max_length=10,null=True,blank=True)
    place_of_birth= models.CharField(max_length=100,null=True,blank=True)
    dob = models.DateField(null=True,blank=True)
    profile = models.ImageField(upload_to='profile/', default='prifile/default.png')
    is_active = models.BooleanField(default=True)
    created= models.DateTimeField(auto_now_add=True )
    updated= models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'patients'
        ordering = ["-created"]

    def __str__(self):
        return self.name
    
class doctor(models.Model):
    doctor_id = models.IntegerField(null=False,blank=False,unique=True)
    first_name = models.CharField(max_length=100,null=False,blank=False)
    last_name =models.CharField(max_length=100,null=False,blank=False)
    sex =models.CharField(max_length=6,null=False,blank=False,choices={"female":"Female","male":"Male"})
    dob = models.DateField(null=False,blank=False)
    pictureprofile = models.ImageField(upload_to='media/',default='media/profile.png')
    is_active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table='doctor'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class appointment(models.Model):
    patient = models.ForeignKey(patients,on_delete=models.CASCADE)
    doctor = models.ForeignKey(doctor,on_delete=models.CASCADE)
    reason = models.CharField(max_length=200,null=True,blank=True)
    dateappointment = models.DateTimeField(null=False,blank=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        db_table='appointment'
        ordering = ['-dateappointment']

    def __str__(self):
        return f"{self.patient}- {self.dateappointment}"

    


   