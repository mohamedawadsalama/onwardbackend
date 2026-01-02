from djoser.serializers import UserCreateSerializer, UserSerializer
from .models import *
from rest_framework import serializers


class CustomUserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = CustomUser
        fields = ("id", "email", "username", "first_name", "last_name", "password", "date_of_birth", "phone", 
                  "country", "education_level", "current_goal", "career_fields", "skills", "career_development_time", "previous_experience", "desired_opportunities", "terms_conditions", "profile_picture")


class CustomUserSerializer(UserSerializer):
    class Meta(UserSerializer.Meta):
        model = CustomUser
        fields = ("id", "email", "username", "first_name", "last_name", "date_of_birth", "country", "education_level", "current_goal", "carrer_fields", "skills", "career_development_time", "previous_experience", "desired_opportunities", "terms_conditions", "profile_picture")

    def create(self, validated_data):
        user = CustomUser(**validated_data)
        user.is_active = False
        user.save()
        return user

class ProfileAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileAnalysis
        fields = '__all__'