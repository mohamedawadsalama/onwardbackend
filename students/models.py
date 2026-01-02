from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
class CustomUser(AbstractUser):
    date_of_birth = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    education_level = models.CharField(max_length=100, blank=True, null=True)
    current_goal = models.CharField(max_length=255, blank=True, null=True)
    career_fields = models.CharField(max_length=255, blank=True, null=True) # Or models.ImageField(upload_to='images/')
    skills = models.CharField(max_length=255, blank=True, null=True)
    career_development_time = models.CharField(max_length=255, blank=True, null=True)
    previous_experience = models.CharField(max_length=255, blank=True, null=True)
    desired_opportunities = models.CharField(max_length=255, blank=True, null=True)
    terms_conditions = models.CharField(max_length=255, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    joined_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        return self.username
    
class ProfileAnalysis(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    current_goal = models.CharField(max_length=255)
    carrer_fields = models.CharField(max_length=255) # Or models.ImageField(upload_to='images/')
    skills = models.CharField(max_length=255)
    career_development_time = models.CharField(max_length=255)
    previous_experience = models.CharField(max_length=255)
    desired_opportunities = models.CharField(max_length=255)
    terms_conditions = models.CharField(max_length=255)
    updated_at = models.DateTimeField(auto_now_add=True)