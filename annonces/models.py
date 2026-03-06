from django.db import models
from django.contrib.auth.models import User


class Marque(models.Model):
    """
    Représente une marque de téléphone (Apple, Samsung, Xiaomi, Huawei...)
    """
    nom = models.CharField(max_length=100, help_text="Nom de la marque")
    pays_origine = models.CharField(max_length=100, help_text="Pays d'origine")
    logo_url = models.URLField(blank=True, null=True, help_text="URL du logo (optionnel)")
    
    def __str__(self):
        return self.nom
    
    class Meta:
        verbose_name = "Marque"
        verbose_name_plural = "Marques"



class Modele(models.Model):
    """
    Représente un modèle spécifique de téléphone (iPhone 13, Galaxy S23...)
    """
    nom = models.CharField(max_length=100, help_text="Nom du modèle")
    annee_sortie = models.IntegerField(help_text="Année de sortie")
    prix_neuf = models.DecimalField(max_digits=10, decimal_places=3, help_text="Prix du téléphone neuf en TND")
    marque = models.ForeignKey(Marque, on_delete=models.CASCADE, related_name='modeles', help_text="Chaque modèle appartient à une marque")
    
    def __str__(self):
        return f"{self.marque.nom} {self.nom}"
    
    class Meta:
        verbose_name = "Modèle"
        verbose_name_plural = "Modèles"
        unique_together = ['nom', 'marque']  



class Vendeur(models.Model):
    """
    Représente une personne qui vend des téléphones
    """
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vendeur')
    
    
    nom_complet = models.CharField(max_length=200, help_text="Nom et prénom du vendeur")
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, help_text="Numéro de téléphone")
    
    
    ville = models.CharField(max_length=100)
    adresse = models.TextField(blank=True)
    
    
    date_inscription = models.DateTimeField(auto_now_add=True)
    est_actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.nom_complet} - {self.ville}"
    
    class Meta:
        verbose_name = "Vendeur"
        verbose_name_plural = "Vendeurs"