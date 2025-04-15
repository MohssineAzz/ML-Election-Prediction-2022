# 📄 Contribution de l'étudiant A – Préparation des données

L'étape de préparation des données a consisté à fusionner les différentes sources d'information disponibles pour chaque commune avec les résultats électoraux. Pour cela, j’ai d’abord chargé et fusionné les quatre fichiers socio-démographiques (niveau de vie, population par âge, caractéristiques INSEE et données géographiques) dans un seul DataFrame nommé `df`. Ces données ont ensuite été jointes au fichier `results_train.csv`, contenant les résultats du second tour de l’élection présidentielle de 2022, en utilisant le code INSEE comme identifiant unique de commune.

Les colonnes inutilisables pour la modélisation, comme les noms de candidats, les pourcentages intermédiaires (`% Blancs/Vot`, `% Nuls/Ins`, etc.), ou les identifiants non pertinents (`N°Panneau`, `Nom`, etc.), ont été supprimées dans une liste `drop_cols`. Cela a permis d’obtenir une version propre et exploitable du fichier d'entraînement, `train_cleaned.csv`, contenant uniquement les variables explicatives utilisables dans un modèle.

Enfin, j’ai effectué le même traitement sur le fichier `results_test.csv` pour produire `test_cleaned.csv`, en m’assurant que les deux fichiers ont exactement les mêmes colonnes (à l’exception de la cible `macron_score`, absente du test). Ces fichiers sont désormais prêts à être utilisés pour entraîner les modèles et effectuer les prédictions finales à soumettre sur Kaggle.

---

## 📊 Pipeline de traitement des données

```
Chargement des données socio-démographiques (4 fichiers) → df
→ Chargement des résultats électoraux → results_train.csv
→ Fusion avec df → train_merged.csv
→ Suppression des colonnes inutiles → train_cleaned.csv
→ Chargement de results_test.csv & fusion avec df → test_merged.csv
→ Suppression des mêmes colonnes → test_cleaned.csv
```

---

## 🧹 Annexe : Colonnes supprimées dans le nettoyage (`drop_cols`)

- **Identifiants ou données personnelles** : `insee_code`, `Nom`, `Prénom`, `Sexe`, `N°Panneau`
- **Colonnes liées au vote (absentes du test)** : `Voix`, `% Voix/Exp`, `% Vot/Ins`, `Abstentions`, `Blancs`, `Nuls`, etc.
- **Colonnes textuelles non exploitables** : `Libellé de la commune`, `Libellé du département`, `Etat saisie`
- **Colonnes vides / artefacts Excel** : `Unnamed: 26` à `Unnamed: 32`
