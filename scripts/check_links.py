"""Vérifie que les liens relatifs des fichiers Markdown pointent vers des fichiers existants."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"')
# Liens vers l'interface GitHub (issues, discussions...), pas vers des fichiers.
GITHUB_UI = re.compile(r"^(\.\./)+(issues|discussions|blob)\b")

broken = []
for page in ROOT.rglob("*.md"):
    text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
    for match in LINK.finditer(text):
        target = (match[1] or match[2]).split("#")[0]
        if not target or "://" in target or target.startswith("mailto:") or GITHUB_UI.match(target):
            continue
        if not (page.parent / target).exists():
            broken.append(f"{page.relative_to(ROOT)} -> {target}")

print("\n".join(broken) or "Tous les liens relatifs sont valides.")
sys.exit(1 if broken else 0)
