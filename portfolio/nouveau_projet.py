#!/usr/bin/env python3
"""
Crée un nouveau projet à partir du modèle.

Usage :
    python nouveau_projet.py "Simulation d'un jet en impact"
"""
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).parent / "projects"

if len(sys.argv) < 2:
    sys.exit('Usage : python nouveau_projet.py "Titre du projet"')

titre = " ".join(sys.argv[1:])
slug = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode()
slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")

numeros = [int(m.group(1)) for p in RACINE.glob("*.md") if (m := re.match(r"(\d+)-", p.name))]
n = max(numeros, default=0) + 1

modele = (RACINE / "_modele.md").read_text(encoding="utf-8")
modele = modele.replace('titre: "Titre du projet"', f'titre: "{titre}"').replace("ordre: 99", f"ordre: {n}")

cible = RACINE / f"{n:02d}-{slug}.md"
cible.write_text(modele, encoding="utf-8")
print(f"[OK] Créé : {cible.relative_to(RACINE.parent)}")
print("     Il est en brouillon. Passe 'brouillon: false' quand il est prêt.")
