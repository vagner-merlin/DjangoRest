from .models import Project
from rest_framework import viewsets , permissions
from .serializers import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    permission_classes = [permissions.AllowAny]
    #cualquiera cliente puede solicitar datos al servidor
    serializer_class = ProjectSerializer

#rest framework nos permite crear apis rest de manera sencilla nos permite hacer crud si crear vistas
