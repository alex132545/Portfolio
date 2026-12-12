---
titre: "Éjecteur-mélangeur refroidi : CAO et maillage pour calcul couplé"
resume: "Autoformation SpaceClaim et Fluent Meshing sur un éjecteur coaxial à chemise de refroidissement, préparé pour un calcul thermique fluide/solide (CHT)."
date: "2026-12"
ordre: 7
outils: ["SpaceClaim", "Fluent Meshing", "Ansys Fluent"]
tags: ["Thermique", "Maillage", "Autoformation"]
image: "ejecteur-plan.webp"
brouillon: false
---

## Contexte

Monter en compétence sur la chaîne Ansys complète, de la CAO au maillage, sur une géométrie qui combine plusieurs difficultés : écoulement compressible dans une tuyère, mélange de deux flux et transfert de chaleur à travers une paroi refroidie.

## Géométrie

Éjecteur coaxial de 280 mm de long, à partir d'un plan coté :

- Tuyère primaire convergente-divergente (entrée Ø40, col Ø16)
- Piquage secondaire Ø30 qui alimente la chambre de mélange (Ø80)
- Chemise de refroidissement annulaire autour de la chambre (Ø104), avec entrée et sortie d'eau Ø12
- Diffuseur de 100 mm jusqu'à Ø120 en sortie

## Méthode

- **CAO sous SpaceClaim** : extraction des volumes fluides (gaz et eau de refroidissement) et des parois solides, topologie partagée pour un maillage conforme aux interfaces
- **Maillage sous Fluent Meshing** (workflow Standalone) : maillage Poly-Hexcore avec couches de prismes en proche paroi

## Difficultés rencontrées

Avec quatre corps (deux fluides, deux solides), le calcul des régions échouait et la région de la chemise d'eau n'était pas créée. J'ai résolu le problème en fusionnant les deux solides en un seul corps dans SpaceClaim, ce qui ramène le modèle à trois corps.

## Résultats

[Vue du maillage en coupe, statistiques de qualité (skewness, orthogonalité), nombre de cellules. Puis, quand le calcul tournera : champs de température dans la paroi et dans l'eau.]

## Ce que j'en retiens

[1 à 3 phrases.]
