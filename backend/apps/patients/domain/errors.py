"""
apps/patients/domain/errors.py  .souvent appelle => exceptions.py

erreurs metier du module patients. Chaque erreur a un code , un nom  et un message clair

Ce fichier contient du code pour gerer les errreurs propre 
au module patient  et herite des  erreurs communes de : core/kernel/errors
"""

from core.kernel.errors import ConflictError, NotFoundError, ValidationFailed


class InvalidPatientData(ValidationFailed):
    pass


class DuplicatePatientError(ConflictError):
    code = "duplicate_patient"
    default_message = "Un patient de même nom, prénom et date de naissance existe déjà."

class PatientNotFoundError(NotFoundError):
    code            = "patient_not_found"
    default_message = "Le patient demande est introuvable."
