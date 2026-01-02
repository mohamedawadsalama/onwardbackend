from django.http import HttpResponse
from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework import viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework import generics, permissions

# A simple function-based view
def index(request):
    return HttpResponse("Hello, world! This is the index page.")


class ProfileAnalysisViewSet(viewsets.ModelViewSet):
    queryset = ProfileAnalysis.objects.all()
    serializer_class = ProfileAnalysisSerializer
    parser_classes = [MultiPartParser, FormParser] 
    permission_classes = [permissions.AllowAny]
    
    