from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Marque, Modele, Vendeur
from .serializers import MarqueSerializer, ModeleSerializer, VendeurSerializer


class MarqueListView(generics.ListAPIView):
    """
    Liste toutes les marques
    """
    queryset = Marque.objects.all()
    serializer_class = MarqueSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nom']


class ModeleListView(generics.ListAPIView):
    """
    Liste tous les modèles
    """
    queryset = Modele.objects.all()
    serializer_class = ModeleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['marque__nom']
    search_fields = ['nom']


class VendeurListView(generics.ListAPIView):
    """
    Liste tous les vendeurs
    """
    queryset = Vendeur.objects.all()
    serializer_class = VendeurSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nom_complet', 'ville']


class VendeurDetailView(generics.RetrieveAPIView):
    """
    Détails d'un vendeur spécifique
    """
    queryset = Vendeur.objects.all()
    serializer_class = VendeurSerializer