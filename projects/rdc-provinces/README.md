# rdc-provinces 🇨🇩

Les 26 provinces de la RDC en Python et en JSON : code ISO 3166-2, chef-lieu et ancienne
province (avant le découpage de 2015). Aucune dépendance, Python 3.9+.

*The 26 provinces of the DR Congo: ISO codes, capitals and pre-2015 provinces.*

## Installation

Depuis ce dossier :

```bash
pip install .
```

## Utilisation

```bash
rdc-provinces                      # les 26 provinces
rdc-provinces kolwezi              # par code, nom ou chef-lieu
rdc-provinces --ancienne Katanga   # les provinces issues du Katanga
rdc-provinces goma --json
```

```python
from rdc_provinces import find, by_former_province

find("lubumbashi").name           # 'Haut-Katanga'
[p.name for p in by_former_province("Katanga")]
```

Pas de Python ? Utilisez directement [`provinces.json`](rdc_provinces/provinces.json).

## Tests

```bash
python -m unittest discover -s tests -t .
```

## Sources des données

- [ISO 3166-2:CD](https://en.wikipedia.org/wiki/ISO_3166-2:CD)
- [Provinces de la RDC](https://en.wikipedia.org/wiki/Provinces_of_the_Democratic_Republic_of_the_Congo)

Une erreur ? Ouvrez une issue avec une source officielle.

## Contribuer

Lisez le [guide de contribution](../../CONTRIBUTING.md) et le
[code de conduite](../../CODE_OF_CONDUCT.md). Premières idées :

- ajouter la superficie de chaque province, avec sa source ;
- ajouter les territoires et les villes ;
- proposer une version JavaScript ou Dart qui lit le même `provinces.json`.

Licence : [MIT](LICENSE).
