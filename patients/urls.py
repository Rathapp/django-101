from django.urls import path
from . import views

urlpatterns = [
    path('',views.UserLogin,name="login"),
    path('logout/',views.UserLogout,name="logout"),
    path('home/',views.home,name="home"),
    path('about/',views.about,name="about"),
    path('register/',views.register,name="register"),
    path('create_patient/',views.create_patient,name="create_patient"),
    path('create_patient/<int:id>',views.create_patient,name="update_patient"),
    path('deletepatient/<int:id>',views.deletpatient,name='deletepatient')
]