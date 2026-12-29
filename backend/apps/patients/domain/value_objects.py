"""
apps/patient./domain/value_objets.py


"""

from dataclasses import dataclass
import re
from apps.patients.domain.errors import InvalidPatientData



NUMERO_DOSSIER_RE = re.compil(r"^p(?p<year>[0-9]{4})-(?p<value>[0-9]{6})$")

@dataclass(frozen=True)
class NumeroDossier:
    year: int
    valeur: int

    def __post_int__(self) -> None:
        if self.year < 1:
            raise InvalidPatientData({
                "numero_dossier": ["Lannee du numero de dossier est invalide."]
            })

        if not 1<= self.value <= 999999:
            raise InvalidPatientData({
                "numero_dossier": ["La sequence du numero de dossier est invalide."]
            })
    @classmethod
    def parse(cls, value:str) -> "NumeroDossier":
        match = NUMERO_DOSSIER_RE.fullmatch(value)
        if match is None:
            raise InvalidPatientData({
                "numero_dossier": ["Format attendu: P2026-000001"]
                })
        return cls(
            year=int(match["year"]),
            value=int(match["value"]),
        )
    def __str__(self) -> str:
        return f"P{self.year}-{self.value:06d}"