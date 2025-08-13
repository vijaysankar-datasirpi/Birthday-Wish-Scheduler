from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import user, Reminder
from .serializer import userSerializer, RemiderSerializer

class userView(ModelViewSet):
    queryset=user.objects.all()
    serializer_class=userSerializer

class reminderView(ModelViewSet):
    queryset=Reminder.objects.all()
    serializer_class=RemiderSerializer