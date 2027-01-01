"""Les 26 provinces de la République démocratique du Congo (aucune dépendance)."""
from __future__ import annotations

import json
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path

__all__ = ["Province", "all_provinces", "find", "by_former_province"]


@dataclass(frozen=True)
class Province:
    code: str               # code ISO 3166-2, ex. "CD-LU"
    name: str
    capital: str | None     # None pour Kinshasa (ville-province)
    former_province: str    # province d'avant le découpage de 2015

    def to_dict(self) -> dict:
        return asdict(self)


def _normalize(text: str) -> str:
    """Ignore les accents, la casse, les espaces et les traits d'union."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed.casefold() if c.isalnum())


_DATA = Path(__file__).with_name("provinces.json")
_PROVINCES = tuple(Province(**row) for row in json.loads(_DATA.read_text(encoding="utf-8")))


def all_provinces() -> tuple[Province, ...]:
    return _PROVINCES


def find(query: str) -> Province | None:
    """Cherche par code (CD-LU ou LU), nom de province ou chef-lieu."""
    q = _normalize(query)
    if not q:
        return None
    # Les codes et les noms sont prioritaires sur les chefs-lieux.
    for p in _PROVINCES:
        if q in (_normalize(p.code), _normalize(p.code[3:]), _normalize(p.name)):
            return p
    for p in _PROVINCES:
        if p.capital and q == _normalize(p.capital):
            return p
    return None


def by_former_province(name: str) -> list[Province]:
    """Provinces actuelles issues d'une ancienne province (ex. "Katanga")."""
    q = _normalize(name)
    return [p for p in _PROVINCES if _normalize(p.former_province) == q]
