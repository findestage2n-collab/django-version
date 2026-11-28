"""
    accounts/domain/ports.py
    decrire comment stocker et recuperer les comptes utilisateurs et les roles, sans details d'implementation.
    Les regles pour gerer les comptes utilisateurs:
        rechercher les utilisateurs ,
        ajouter un nouvel utilisateur,
        vérifier l'existence d'un nom d'utilisateur,
        récupérer un utilisateur actif par son identifiant public,
        obtenir les noms de rôles existants et
        valider les mots de passe selon la politique définie dans les paramètres Django, ect

"""

from collections.abc import Iterable
from typing import Protocol
from uuid import UUID

from .entities import NewUser, UserAccount


class UserRepository(Protocol):
    def username_exists(self, username: str) -> bool: ...
    def add(self, user: NewUser, *, password: str, roles: Iterable[str]) -> UserAccount: ...
    def get_active(self, public_id: UUID) -> UserAccount | None: ...


class RoleRepository(Protocol):
    def existing_names(self, names: Iterable[str]) -> set[str]: ...


class PasswordPolicy(Protocol):
    def problems(self, password: str, user: NewUser) -> list[str]:
        """Liste des défauts du mot de passe (vide = accepté)."""
        ...
