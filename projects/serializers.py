#nos permite llamar los models de models.py
#nos permite convertir los models a json

from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'title', 'description', 'technologies', 'created_at')
        #campos de moldes 
        read_only_fields = ('created_at',)
        #solo de lectura
        #el campo created_at no se puede modificar

