---
titre: "Stage de fin d'études : simulation LES d'incendie chez EuroCFD"
resume: "Validation de FDS sur cas de référence, puis comparaison FDS / Ansys Fluent sur un feu de brûleur de 59 kW avec calibration du modèle de combustion."
date: "2026"
ordre: 1
outils: ["FDS", "PyroSim", "Ansys Fluent", "SpaceClaim", "Python (fdsreader)", "UDF (C)", "MPI"]
tags: ["Combustion", "Incendie", "V&V", "Stage"]
image: ""
brouillon: false
---

## Contexte

Stage de fin d'études chez EuroCFD, bureau d'études en mécanique des fluides numérique. Le sujet : la simulation LES d'incendies en milieu confiné. Le stage s'est déroulé en deux volets. J'ai d'abord établi la fiabilité de FDS, puis je l'ai confronté à un code généraliste, Ansys Fluent.

## Volet 1 : vérification et validation de FDS

La démarche suit trois niveaux : vérification NIST, reproduction des benchmarks NIST, puis validation indépendante sur données expérimentales.

| Cas | Configuration | Points étudiés |
|---|---|---|
| NIST FSE 2008 | Salle ISO 9705, n-heptane | 3 maillages (0,06 / 0,075 / 0,1 m), écart mesuré par NRMSE |
| FAA B707 | Soute cargo d'avion | Sensibilité au maillage, découpage MPI |
| Steckler | Compartiment ventilé | Critère D*/δx, couche chaude (méthode de Janssens et Tran) |

J'ai aussi développé l'outillage Python associé :

- Scripts basés sur `fdsreader` : profils de température de paroi, extraction de coupes, hauteur de couche chaude
- Interpolation des données expérimentales numérisées sur la grille de calcul, pour calculer la NRMSE
- Méthode d'alignement des maillages multi-blocs pour le calcul parallèle, et mesure de l'efficacité MPI
- Développement d'une interface graphique pour FDS sous Linux (pré et post-traitement), intégrée à un lanceur de calculs interne. Code non publié.

[Figure : comparaison calcul / expérience avec bandes d'incertitude, NRMSE par maillage.]

## Volet 2 : FDS face à Fluent sur un feu de brûleur

Le cas est une flamme d'éthylène avec un débit de 1,25 g/s et un HRR de référence de 59 kW. Les deux codes traitent la combustion de façon différente. FDS utilise une approche contrôlée par le mélange, avec fraction de mélange et relation d'état. L'EDM de Fluent dépend du rapport ε/k et a besoin de produits déjà présents pour s'allumer.

**Mise en données**

- **Fluent** : LES (WALE), Species Transport avec EDM, réaction globale en une étape, rayonnement P1, modèle de suie Khan-Greeves
- **FDS** : LES et VLES, maillage uniforme de 2 cm
- **Dimensionnement du maillage LES** à partir de l'échelle intégrale de turbulence, ce qui donne Δ ≈ 5 mm dans la zone de flamme
- **Validation physique** par corrélations : hauteur de flamme de Heskestad, vitesse sur l'axe de McCaffrey

**Résultats clés**

- **Calibration de la constante A de Magnussen.** Avec la valeur par défaut (A = 4) et un maillage de 2 cm, la flamme ne s'amorce pas (HRR ≈ 1 kW). Pour A entre 6 et 9, le HRR forme un plateau à 59 kW, qui correspond au HRR théorique. La transition est brutale en dessous de A = 5 : il n'existe pas une valeur physique unique, mais une plage de calibration.
- **Effet du maillage.** À 1 cm, A = 4 suffit à retrouver les 59 kW. La résolution compense donc le rôle de A.
- **Même HRR, flamme différente.** Plus A augmente, plus la flamme s'affine et plus la température maximale monte (de 1540 K à 2270 K), à HRR global identique.
- **Milieu confiné.** FDS prédit une extinction par sous-oxygénation, avec un indice limite d'oxygène de 9 % sur ce cas, contre 12 % couramment cité. Fluent produit nettement plus de suie que FDS.

[Figure : HRR en fonction de A, planche des profils de température.]

## Ce que j'en retiens

[1 à 3 phrases, par exemple sur la dépendance des modèles de combustion au maillage et l'intérêt d'une démarche V&V rigoureuse.]
