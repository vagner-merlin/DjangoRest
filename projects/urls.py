from rest_framework import routers
from .api import ProjectViewSet

router = routers.DefaultRouter()

router.register('api/projects' , ProjectViewSet , 'projects')
#genera las rutas para el api rest de proyectos
# puth get delete post

urlpatterns = router.urls