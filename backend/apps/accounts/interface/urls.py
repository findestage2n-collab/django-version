""" accounts/api/urls.py

    Fichier de configuration des routes pour l'API des comptes.
    
    Il joue le rôle de routeur pour les différentes vues de l'API des comptes, en définissant les chemins d'URL et les vues correspondantes.
    c'est le point d'entrée pour les requêtes HTTP liées aux comptes, telles que :
    
    la connexion,
    le rafraîchissement du token, 
    la déconnexion
    la récupération des informations de l'utilisateur connecté.   
"""
from django.urls import path

from . import views

urlpatterns = [
    path("login/", views.LoginView.as_view(), name="login"),
    path("refresh/", views.RefreshView.as_view(), name="refresh"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("me/", views.MeView.as_view(), name="me"),
]
