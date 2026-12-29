"""
apps/patients/domain/ports.py

interface utilises par le domaine : le domaine dit ce dont il a besoin, l'infrastructure le fournit et l'implemente.

encore appele  souvent : interface_repositories
"""

from dataclasses import dataclass
from datetime import date
from typing import Protocol
from uuid import UUID

from core.kernel.ports import ResultSet

from .entities import Patient, Sexe

SORTABLE_FIELDS = ("nom", "prenom", "created_at", "numero_dossier")


@dataclass(frozen=True)
class PatientSearch:
    """
    D'ecrire les criteres d'une recherche
    """
    q: str = ""  # nom, prénom, n° de dossier ou téléphone (contient)
    sexe: Sexe | None = None
    created_after: date | None = None
    created_before: date | None = None
    ordering: str = "-created_at"  # champ de SORTABLE_FIELDS, préfixé de « - » pour décroissant


class DossierSequence(Protocol):
    """
    Definit l'obtension d'un numero de dossier 
    """
    def next_value(self, year: int) -> int:
        """Prochain numéro d'ordre de l'année (sûr en accès concurrent)."""
        ...


class PatientRepository(Protocol):

    """
    D'ecrire les operations necessaires pour :
    creer , lire , modifier , rechercher et detecter les doublons. 
    """
    def add(self, patient: Patient) -> Patient: ...
    def get(self, public_id: UUID) -> Patient | None:
        """Retourne un patient NON archivé, ou None."""
        ...

    def save(self, patient: Patient) -> None: ...
    def has_duplicate(self, *, nom: str, prenom: str, date_naissance: date | None,) -> bool:
        """Un AUTRE patient de mêmes nom, prénom et date de naissance existe-t-il ?"""
        ...

    def search(self, criteria: PatientSearch) -> ResultSet[Patient]: ...


