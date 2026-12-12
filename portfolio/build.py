#!/usr/bin/env python3
"""
Génère le site du portfolio dans le dossier `site/`.

Usage :
    python build.py              -> génère le site
    python build.py --brouillons -> inclut aussi les projets en brouillon (aperçu local)
    python build.py --serve      -> génère puis ouvre un aperçu sur http://localhost:8000

Dépendances : pip install markdown pyyaml
"""
import argparse
import html
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml

RACINE = Path(__file__).parent
SORTIE = RACINE / "site"
GABARITS = RACINE / "templates"


def lire_projet(chemin: Path) -> dict:
    texte = chemin.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", texte, re.S)
    if not m:
        sys.exit(f"[ERREUR] {chemin.name} : en-tête '---' manquant ou mal fermé.")
    meta = yaml.safe_load(m.group(1)) or {}
    meta.setdefault("titre", chemin.stem)
    meta.setdefault("resume", "")
    meta.setdefault("ordre", 99)
    meta.setdefault("outils", [])
    meta.setdefault("tags", [])
    meta.setdefault("image", "")
    meta.setdefault("brouillon", False)
    meta["slug"] = re.sub(r"^\d+-", "", chemin.stem)
    meta["contenu"] = markdown.markdown(m.group(2), extensions=["extra", "sane_lists"])
    return meta


def remplir(gabarit: str, valeurs: dict) -> str:
    return re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: str(valeurs.get(m.group(1), "")), gabarit)


def puces(liste, classe="puce"):
    return "".join(f'<span class="{classe}">{html.escape(str(x))}</span>' for x in liste)


def image_html(nom, alt, classe):
    if nom:
        return f'<img class="{classe}" src="assets/img/{html.escape(nom)}" alt="{html.escape(alt)}">'
    return f'<div class="{classe} vide">Figure à ajouter</div>'


def liens_contact(c: dict) -> str:
    out = []
    if c.get("email"):
        out.append(f'<a href="mailto:{c["email"]}">E-mail</a>')
    for cle, label in (("linkedin", "LinkedIn"), ("github", "GitHub"), ("cv", "CV (PDF)")):
        if c.get(cle):
            out.append(f'<a href="{html.escape(c[cle])}" target="_blank" rel="noopener">{label}</a>')
    return "".join(out)


def construire(inclure_brouillons=False):
    cfg = yaml.safe_load((RACINE / "config.yaml").read_text(encoding="utf-8"))
    base = (GABARITS / "base.html").read_text(encoding="utf-8")
    g_index = (GABARITS / "index.html").read_text(encoding="utf-8")
    g_projet = (GABARITS / "projet.html").read_text(encoding="utf-8")

    projets = [lire_projet(p) for p in sorted((RACINE / "projects").glob("*.md"))
               if not p.name.startswith("_")]
    masques = [p for p in projets if p["brouillon"] and not inclure_brouillons]
    projets = sorted([p for p in projets if p not in masques], key=lambda p: (p["ordre"], p["titre"]))

    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir()
    shutil.copytree(RACINE / "assets", SORTIE / "assets")

    commun = {
        "nom": html.escape(cfg.get("nom", "")),
        "titre_site": html.escape(cfg.get("titre", "")),
        "couleur": cfg.get("couleur", "#d9480f"),
        "contact": liens_contact(cfg.get("contact", {})),
    }

    # Pages projet
    for p in projets:
        corps = remplir(g_projet, {
            "titre": html.escape(p["titre"]),
            "resume": html.escape(p["resume"]),
            "date": html.escape(str(p.get("date", ""))),
            "outils": puces(p["outils"]),
            "tags": puces(p["tags"], "tag"),
            "image": image_html(p["image"], p["titre"], "figure-principale"),
            "contenu": p["contenu"],
            "brouillon": '<p class="alerte">Brouillon : non visible sur le site publié.</p>' if p["brouillon"] else "",
        })
        (SORTIE / f"{p['slug']}.html").write_text(
            remplir(base, {**commun, "page_titre": html.escape(p["titre"]), "corps": corps}), encoding="utf-8")

    # Page d'accueil
    cartes = "".join(f"""
      <a class="carte" href="{p['slug']}.html" data-tags="{html.escape(' '.join(p['tags']))}">
        {image_html(p['image'], p['titre'], 'vignette')}
        <div class="carte-texte">
          <div class="tags">{puces(p['tags'], 'tag')}</div>
          <h3>{html.escape(p['titre'])}</h3>
          <p>{html.escape(p['resume'])}</p>
          <div class="outils">{puces(p['outils'])}</div>
        </div>
      </a>""" for p in projets)

    tous_tags = sorted({t for p in projets for t in p["tags"]})
    filtres = '<button class="filtre actif" data-tag="*">Tous</button>' + "".join(
        f'<button class="filtre" data-tag="{html.escape(t)}">{html.escape(t)}</button>' for t in tous_tags)

    competences = "".join(
        f'<div class="bloc-comp"><h4>{html.escape(k)}</h4>{puces(v)}</div>'
        for k, v in (cfg.get("competences") or {}).items())

    photo = cfg.get("photo")
    corps = remplir(g_index, {
        "photo": f'<img class="photo" src="assets/img/{photo}" alt="">' if photo else "",
        "nom": commun["nom"],
        "titre_site": commun["titre_site"],
        "accroche": html.escape(cfg.get("accroche", "")),
        "recherche": html.escape(cfg.get("recherche", "")),
        "contact": commun["contact"],
        "competences": competences,
        "filtres": filtres,
        "cartes": cartes,
    })
    (SORTIE / "index.html").write_text(
        remplir(base, {**commun, "page_titre": commun["nom"], "corps": corps}), encoding="utf-8")

    print(f"[OK] {len(projets)} projet(s) publié(s) dans site/")
    for p in masques:
        print(f"     masqué (brouillon) : {p['titre']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--brouillons", action="store_true", help="inclure les brouillons")
    ap.add_argument("--serve", action="store_true", help="aperçu local sur le port 8000")
    a = ap.parse_args()
    construire(a.brouillons)
    if a.serve:
        import functools, http.server, webbrowser
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SORTIE))
        print("Aperçu : http://localhost:8000  (Ctrl+C pour arrêter)")
        webbrowser.open("http://localhost:8000")
        http.server.ThreadingHTTPServer(("", 8000), h).serve_forever()
