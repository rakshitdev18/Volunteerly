from django.db import models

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
    first_name = models.OneToOneField(Registration, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

    def __str__(self):
        return f"Profile of {self.user.first_name} {self.user.last_name}"