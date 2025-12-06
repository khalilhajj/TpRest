from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartementViewSet, EvenementViewSet, EtudiantViewSet, InscriptionViewSet
 
router = DefaultRouter()
router.register('departements', DepartementViewSet)
router.register('evenements', EvenementViewSet)
router.register('etudiants', EtudiantViewSet)
router.register('inscriptions', InscriptionViewSet)
 
urlpatterns = [
    path('api/', include(router.urls)),
]