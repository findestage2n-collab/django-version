"""API publique du module `accounts`. accounts/public.py
   C'est la porte d'entrée pour les fonctionnalités liées aux comptes utilisateurs,telles que:
     la création de compte, 
     la connexion et 
     la déconnexion.
   Il expose les cas d'utilisation (use cases) pour ces fonctionnalités, 
   en utilisant :
   les entités et 
   les ports définis dans le domaine, 
   ainsi que les implémentations concrètes des dépôts (repositories) et 
   de la politique de mot de passe.

   Il fournit une interface simple pour interagir avec le module `accounts` depuis d'autres parties de l'application, 
   en encapsulant la logique métier et les détails d'implémentation.
"""

from .composition import build_create_user, build_get_user
from .domain.entities import NewUser, UserAccount

__all__ = ["NewUser", "UserAccount", "build_create_user", "build_get_user"]
