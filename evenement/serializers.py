from rest_framework import serializers
from .models import Departement, Evenement, Etudiant, Inscription
 
class DepartementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departement
        fields = '__all__'
 
class EvenementSerializer(serializers.ModelSerializer):
    departement_nom = serializers.CharField(source='departement.nom', read_only=True)
    places_restantes = serializers.SerializerMethodField()
    class Meta:
        model = Evenement
        fields = '__all__'
 
    def get_places_restantes(self, obj):
        inscriptions_confirmees = obj.inscriptions.filter(statut='CONFIRMEE').count()
        return obj.capacite_max - inscriptions_confirmees
 
 
class EtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = '__all__'
 
class InscriptionSerializer(serializers.ModelSerializer):
    etudiant_nom = serializers.CharField(source='etudiant.nom', read_only=True)
    etudiant_prenom = serializers.CharField(source='etudiant.prenom', read_only=True)
    evenement_titre = serializers.CharField(source='evenement.titre', read_only=True)
 
    class Meta:
        model = Inscription
        fields = '__all__'