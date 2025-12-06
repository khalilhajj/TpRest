from rest_framework import viewsets
from .models import Departement, Evenement, Etudiant, Inscription
from .serializers import (
    DepartementSerializer,
    EvenementSerializer,
    EtudiantSerializer,
    InscriptionSerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.decorators import action
from django.utils import timezone
from rest_framework.response import Response

class DepartementViewSet(viewsets.ModelViewSet):
    queryset = Departement.objects.all()
    serializer_class = DepartementSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['nom', 'code']
 
 
class EvenementViewSet(viewsets.ModelViewSet):
    queryset = Evenement.objects.all()
    serializer_class = EvenementSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['type_evenement', 'departement']
    search_fields = ['titre', 'description', 'lieu']

    @action(detail=True, methods=['get'])
    def participants(self, request, pk=None):
        evenement = self.get_object()
        inscriptions = evenement.inscriptions.filter(statut='CONFIRMEE')
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def a_venir(self, request):
        evenements = Evenement.objects.filter(date_debut__gte=timezone.now())
        serializer = self.get_serializer(evenements, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def nombre_participants(self, request, pk=None):
        evenement = self.get_object()
        count = evenement.inscriptions.filter(statut='CONFIRMEE').count()
        return Response({'nombre_participants': count})
 
class EtudiantViewSet(viewsets.ModelViewSet):
    queryset = Etudiant.objects.all()
    serializer_class = EtudiantSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['niveau_etudes']
    search_fields = ['nom', 'prenom', 'numero_etudiant', 'email']
 
    @action(detail=True, methods=['get'])
    def inscriptions(self, request, pk=None):
        etudiant = self.get_object()
        inscriptions = etudiant.inscriptions.all()
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)
 
class InscriptionViewSet(viewsets.ModelViewSet):
    queryset = Inscription.objects.all()
    serializer_class = InscriptionSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['statut', 'present']
    search_fields = ['etudiant__nom', 'etudiant__prenom', 'evenement__titre']
 
    @action(detail=True, methods=['post'])
    def confirmer(self, request, pk=None):
        inscription = self.get_object()
        inscription.statut = 'CONFIRMEE'
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)
 
    @action(detail=True, methods=['post'])
    def annuler(self, request, pk=None):
        inscription = self.get_object()
        inscription.statut = 'ANNULEE'
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)
 
    @action(detail=True, methods=['post'])
    def marquer_present(self, request, pk=None):
        inscription = self.get_object()
        if inscription.statut != 'CONFIRMEE':
            return Response(
                {'error': 'Seules les inscriptions confirmées peuvent être marquées comme présentes.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        inscription.present = True
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)