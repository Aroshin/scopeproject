from django.db import models
import datetime

class Hobby(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class Registration(models.Model):
    Gender_choices = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Others')
]
    firstname = models.CharField(max_length=30, default="NA")
    lastname = models.CharField(max_length=30, default="NA")
    gender = models.CharField(max_length=1, choices=Gender_choices, default="M")
    Date_of_birth = models.DateField(default=datetime.date.today)
    country = models.CharField(max_length=30, default='NA')
    state = models.CharField(max_length=30, default='NA')
    city = models.CharField(max_length=30, default='NA')
    Email = models.EmailField(default="NA")
    phone = models.CharField(max_length=30, default="NA")
    hobbies = models.ManyToManyField(Hobby, blank=True)  
    otp =models.CharField(max_length=20,default="NA")
    password =models.CharField(max_length=20,default="NA")
    files = models.FileField(upload_to='documents/', blank=True, null=True)
    data = models.JSONField(null=True,blank=True)

    class Meta:
        verbose_name_plural = 'Registration'

    def __str__(self):
        return self.firstname
    
class CourseTable(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    fee = models.CharField(max_length=100)
    form_type = models.CharField(max_length=50,default="NA")

    class Meta:
        verbose_name_plural = 'CourseTable'
    def _str_(self):
        return self.title