from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from annonces.models import Marque, Modele, Vendeur

class Command(BaseCommand):
    help = 'Ajoute des données de test'

    def handle(self, *args, **kwargs):
        
        marques_data = [
            {'nom': 'Apple', 'pays_origine': 'USA', 'logo_url': 'https://example.com/apple.png'},
            {'nom': 'Samsung', 'pays_origine': 'Corée du Sud', 'logo_url': 'https://example.com/samsung.png'},
            {'nom': 'Xiaomi', 'pays_origine': 'Chine', 'logo_url': 'https://example.com/xiaomi.png'},
            {'nom': 'Huawei', 'pays_origine': 'Chine', 'logo_url': 'https://example.com/huawei.png'},
        ]
        
        for m in marques_data:
            marque, created = Marque.objects.get_or_create(
                nom=m['nom'],
                defaults={
                    'pays_origine': m['pays_origine'],
                    'logo_url': m['logo_url']
                }
            )
            if created:
                self.stdout.write(f"✓ Marque créée: {marque.nom}")
        
        
        modeles_data = [
            {'nom': 'iPhone 14', 'annee_sortie': 2022, 'prix_neuf': 3500.000, 'marque': 'Apple'},
            {'nom': 'iPhone 13', 'annee_sortie': 2021, 'prix_neuf': 2800.000, 'marque': 'Apple'},
            {'nom': 'Galaxy S23', 'annee_sortie': 2023, 'prix_neuf': 3200.000, 'marque': 'Samsung'},
            {'nom': 'Galaxy A54', 'annee_sortie': 2023, 'prix_neuf': 1200.000, 'marque': 'Samsung'},
            {'nom': 'Redmi Note 12', 'annee_sortie': 2022, 'prix_neuf': 800.000, 'marque': 'Xiaomi'},
            {'nom': 'P60 Pro', 'annee_sortie': 2023, 'prix_neuf': 2800.000, 'marque': 'Huawei'},
        ]
        
        for model_data in modeles_data:
            marque = Marque.objects.get(nom=model_data['marque'])
            modele, created = Modele.objects.get_or_create(
                nom=model_data['nom'],
                marque=marque,
                defaults={
                    'annee_sortie': model_data['annee_sortie'],
                    'prix_neuf': model_data['prix_neuf']
                }
            )
            if created:
                self.stdout.write(f"✓ Modèle créé: {modele}")
        
    
        vendeurs_data = [
            {'username': 'ali_tn', 'nom_complet': 'Ali Ben Salem', 'email': 'ali@email.com', 'telephone': '20123456', 'ville': 'Tunis'},
            {'username': 'sarra_tn', 'nom_complet': 'Sarra Khelil', 'email': 'sarra@email.com', 'telephone': '20567890', 'ville': 'Sousse'},
            {'username': 'mohamed_tn', 'nom_complet': 'Mohamed Jmal', 'email': 'mohamed@email.com', 'telephone': '22987654', 'ville': 'Sfax'},
        ]
        
        for v in vendeurs_data:
            user, created = User.objects.get_or_create(
                username=v['username'],
                defaults={
                    'email': v['email']
                }
            )
            
            
            vendeur, created = Vendeur.objects.get_or_create(
                user=user,
                defaults={
                    'nom_complet': v['nom_complet'],
                    'email': v['email'],
                    'telephone': v['telephone'],
                    'ville': v['ville']
                }
            )
            if created:
                self.stdout.write(f"✓ Vendeur créé: {vendeur.nom_complet}")
        
        self.stdout.write(self.style.SUCCESS(' Toutes les données de test ont été ajoutées avec succès!'))