from django.urls import path, include
from .views import userView,reminderView
from rest_framework.routers import DefaultRouter

routers=DefaultRouter()
routers.register(r'reminder',reminderView,basename='reminder')
routers.register(r'users',userView,basename='users')

urlpatterns = [
    path('',include(routers.urls)),
]