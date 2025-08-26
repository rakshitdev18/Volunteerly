from django.db import models
from django.contrib.auth.models import User

class Registration(models.Model):
    USER_TYPE_CHOICES = [
        ('volunteer', 'Volunteer'),
        ('ngo', 'NGO Representative'),
        ('sponser', 'Sponser'),
    ]

    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=False)
    password = models.CharField(max_length=128)  
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.user_type})"


class Profile(models.Model):
    avatar = models.ImageField(upload_to='images/')
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True) 
    bio = models.TextField(blank=True, null=True)
    skills = models.TextField(blank=True, null=True)  
    state = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"