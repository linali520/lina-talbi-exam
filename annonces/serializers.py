from rest_framework import serializers
from .models import Marque, Modele, Vendeur

class MarqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marque
        fields = ['id', 'nom', 'pays_origine', 'logo_url']

class ModeleSerializer(serializers.ModelSerializer):
    
    marque_nom = serializers.CharField(source='marque.nom', read_only=True)
    
    class Meta:
        model = Modele
        fields = ['id', 'nom', 'annee_sortie', 'prix_neuf', 'marque', 'marque_nom']

class VendeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendeur
        fields = ['id', 'nom_complet', 'email', 'telephone', 'ville', 'adresse', 'date_inscription']