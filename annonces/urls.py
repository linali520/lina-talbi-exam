from django.urls import path
from . import views

urlpatterns = [
    path('marques/', views.MarqueListView.as_view(), name='marque-list'),
    path('modeles/', views.ModeleListView.as_view(), name='modele-list'),
    path('vendeurs/', views.VendeurListView.as_view(), name='vendeur-list'),
    path('vendeurs/<int:pk>/', views.VendeurDetailView.as_view(), name='vendeur-detail'),
]