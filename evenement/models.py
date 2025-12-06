from django.db import models
from django.core.exceptions import ValidationError
from datetime import date
 
class Departement(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    email_contact = models.EmailField()
    telephone = models.CharField(max_length=15)
 
    def __str__(self):
        return f"{self.code} - {self.nom}"
 
    class Meta:
        verbose_name = "Département"
        verbose_name_plural = "Départements"
 
class Evenement(models.Model):
    TYPE_CHOICES = [
        ('CONFERENCE', 'Conférence'),
        ('SEMINAIRE', 'Séminaire'),
        ('ATELIER', 'Atelier'),
        ('AUTRE', 'Autre'),
    ]
 
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    lieu = models.CharField(max_length=100)
    capacite_max = models.PositiveIntegerField()
    type_evenement = models.CharField(max_length=20, choices=TYPE_CHOICES)
    cout_participation = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    departement = models.ForeignKey(Departement, on_delete=models.CASCADE, related_name='evenements')
 
   
 
    def __str__(self):
        return self.titre
 
    class Meta:
        verbose_name = "Événement"
        verbose_name_plural = "Événements"
 
class Etudiant(models.Model):
    NIVEAU_CHOICES = [
        ('L1', 'Licence 1'),
        ('L2', 'Licence 2'),
        ('L3', 'Licence 3'),
        ('M1', 'Master 1'),
        ('M2', 'Master 2'),
        ('DOCTORAT', 'Doctorat'),
    ]
 
    numero_etudiant = models.CharField(max_length=10, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    niveau_etudes = models.CharField(max_length=10, choices=NIVEAU_CHOICES)
    date_inscription = models.DateField(auto_now_add=True)
 
   
 
   
 
    class Meta:
        verbose_name = "Étudiant"
        verbose_name_plural = "Étudiants"
 
class Inscription(models.Model):
    STATUT_CHOICES = [
        ('CONFIRMEE', 'Confirmée'),
        ('EN_ATTENTE', 'En attente'),
        ('ANNULEE', 'Annulée'),
    ]
 
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE, related_name='inscriptions')
    evenement = models.ForeignKey(Evenement, on_delete=models.CASCADE, related_name='inscriptions')
    date_inscription = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='EN_ATTENTE')
    present = models.BooleanField(default=False)
 
   
    class Meta:
        unique_together = ['etudiant', 'evenement']
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
 
    def __str__(self):
        return f"{self.etudiant} - {self.evenement}"