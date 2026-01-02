from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'date_of_birth', 'phone', 'country', 'joined_at')
    list_filter = ('country', 'education_level', 'joined_at')
    search_fields = ('username', 'email', 'phone', 'education_level', 'career_fields')
    
@admin.register(ProfileAnalysis)
class ProfileAnalysisAdmin(admin.ModelAdmin):
    list_display = ('user', 'current_goal', 'updated_at')
    list_filter = ('user',)
    search_fields = ('carrer_fields', 'updated_at')