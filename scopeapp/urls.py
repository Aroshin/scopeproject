from django.urls import path
from .import views

urlpatterns=[
    path('index/',views.index, name='index'),
    path('about/',views.about,name='about'),
    path('services/',views.services,name='services'),
    path('team/',views.team,name='team'),
    path('contact/',views.contact,name='contact'),
    path('first/',views.first,name='first'),
    path('forget',views.forget,name='forget'),
    path('otp/',views.otp,name='otp'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('colors/',views.colors,name='colors'),
    path('borders/',views.borders,name='borders'),
    path('animations/',views.animations,name='animations'),
    path('passwords/',views.passwords,name='passwords'),
    path('register/',views.register,name='register'),
    path('make/',views.make,name='make')
]


