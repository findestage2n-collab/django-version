""" accounts/composition.py

    ce fichier relie l'application, le domaine et l'infrastructure du module `accounts` 
    en construisant les cas d'utilisation (use cases) avec leurs dépendances concrètes.

    Dans cette architecture. C'est le seul fichier qui décide « pour enregistrer un utilisateur, on utilise telle base de données et tel journal d'audit ».

    Sans lui, il faudrait choisir entre deux solutions, toutes deux mauvaises :

    1. Les cas d'usage(use cases) importent directement la base de données. Cela viole la Clean Architecture et empêche les tests sans base.
    2. Chaque vue construit elle-même ses outils. Le câblage est alors recopié partout, et l'interface importe l'infrastructure.
    
"""

from core.infrastructure.unit_of_work import DjangoUnitOfWork

from .application.use_cases import CreateUser, GetUser
from .infrastructure.repositories import (
    DjangoPasswordPolicy,
    DjangoRoleRepository,
    DjangoUserRepository,
)


def build_create_user() -> CreateUser:
    return CreateUser(
        users=DjangoUserRepository(),
        roles=DjangoRoleRepository(),
        password_policy=DjangoPasswordPolicy(),
        uow=DjangoUnitOfWork(),
    )


def build_get_user() -> GetUser:
    return GetUser(users=DjangoUserRepository())
