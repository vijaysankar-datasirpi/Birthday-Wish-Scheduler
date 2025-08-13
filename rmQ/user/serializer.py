from rest_framework import serializers
from .models import user, Reminder

class userSerializer(serializers.ModelSerializer):
    class Meta:
        model=user
        fields='__all__'

class RemiderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Reminder
        fields='__all__'


    