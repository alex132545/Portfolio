---
titre: "Interface graphique pour FDS sous Linux"
resume: "Développement d'une interface de pré et post-traitement pour FDS, sur le modèle de PyroSim, intégrée à un lanceur de calculs Qt5."
date: "2026-12"
ordre: 6
outils: ["Python", "Qt5", "FDS 6.10"]
tags: ["Incendie", "Développement"]
image: ""
brouillon: false
---

## Contexte

Sous Linux, FDS n'a pas d'interface graphique équivalente à PyroSim. Tout se fait à la main dans le fichier `.fds` et le post-traitement passe par Smokeview, qui reste limité. Mon objectif est d'ajouter un onglet FDS à un lanceur de calculs existant qui gère déjà Fluent, CFX, STAR et Code_Saturne.

Contrainte : le serveur de calcul n'a pas d'accès Internet, donc toutes les dépendances Python s'installent hors ligne.

## Fonctionnalités

- **Pré-traitement** : lecture d'un fichier `.fds` existant et affichage 3D de la géométrie
- **Édition** : éditeur du fichier en parallèle de la vue 3D, ajout d'obstacles, d'ouvertures et de capteurs (OBST, HOLE, DEVC) qui modifient directement le fichier
- **Lancement** des calculs en local depuis l'interface
- **Post-traitement** : fenêtre de résultats inspirée de ParaView, avec visualisation de la fumée et du feu (Smoke3D)

## En cours

- Suivi du HRR en direct pendant le calcul
- Reprise automatique d'un calcul interrompu
- Réglages de rendu de la fumée et du feu façon PyroSim
- Dessin des obstacles à la souris sur la grille

## Résultats

[Capture de l'interface : vue géométrie + éditeur, puis fenêtre de post-traitement.]

## Ce que j'en retiens

[1 à 3 phrases.]
