# Portfolio

Chaque projet est un fichier texte. Un script les transforme en site web.

## Structure

```
config.yaml          ← ton nom, ta bio, tes liens, tes compétences, la couleur
projects/            ← un fichier .md par projet
  _modele.md         ← modèle vierge (jamais publié)
assets/img/          ← tes figures (PNG, JPG)
assets/style.css     ← l'apparence (facultatif d'y toucher)
templates/           ← la structure HTML (facultatif d'y toucher)
build.py             ← génère le site dans site/
nouveau_projet.py    ← crée un nouveau projet à partir du modèle
```

## Installation (une fois)

```
pip install markdown pyyaml
```

## Au quotidien

| Je veux...                        | Je fais...                                                    |
|-----------------------------------|---------------------------------------------------------------|
| Ajouter un projet                 | `python nouveau_projet.py "Titre du projet"` puis je remplis le fichier |
| Ajouter une figure                | je copie l'image dans `assets/img/` et j'écris son nom dans `image:` |
| Mettre une figure dans le texte   | `![Légende](assets/img/ma_figure.png)`                         |
| Cacher un projet (confidentiel)   | `brouillon: true`                                              |
| Changer l'ordre                   | je modifie `ordre:` (1 = en premier)                           |
| Voir le résultat                  | `python build.py --serve` (ajoute `--brouillons` pour tout voir) |
| Changer la couleur                | champ `couleur:` dans `config.yaml`                            |

Le texte des projets s'écrit en Markdown : `## Titre`, `- liste`, `**gras**`, tableaux, etc.

## Mise en ligne automatique (GitHub Pages, gratuit)

1. Crée un dépôt GitHub (ex. `portfolio`) et envoie-y ce dossier.
2. Sur GitHub : **Settings > Pages > Source : GitHub Actions**.
3. Ensuite, chaque `git push` reconstruit et publie le site tout seul.
   Adresse : `https://<ton-pseudo>.github.io/portfolio/`

```
git add . && git commit -m "Ajout projet X" && git push
```

## Confidentialité

Les projets réalisés en entreprise restent en `brouillon: true` tant que l'employeur n'a pas donné son accord. Un brouillon n'apparaît jamais sur le site publié, même s'il est dans le dépôt. **Attention : si le dépôt GitHub est public, le fichier .md reste lisible.** Pour un projet sensible, garde le fichier hors du dépôt ou utilise un dépôt privé (GitHub Pages fonctionne avec un dépôt privé uniquement sur les offres payantes, vérifie ça avant).
