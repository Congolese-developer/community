from __future__ import annotations

import argparse
import json
import sys

from . import all_provinces, by_former_province, find


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="rdc-provinces", description="Les 26 provinces de la RDC.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("query", nargs="?", help="code, nom ou chef-lieu")
    group.add_argument("--ancienne", help="ancienne province, ex. Katanga")
    parser.add_argument("--json", action="store_true", help="sortie JSON")
    args = parser.parse_args(argv)

    if args.ancienne is not None:
        results = by_former_province(args.ancienne)
    elif args.query is not None:
        match = find(args.query)
        results = [match] if match else []
    else:
        results = list(all_provinces())

    if not results:
        print("Aucune province trouvée.", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps([p.to_dict() for p in results], ensure_ascii=False, indent=2))
    else:
        for p in results:
            print(f"{p.code}  {p.name:<16} {p.capital or '(ville-province)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
