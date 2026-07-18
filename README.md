# Pneumonia Detection Project

Ce projet combine un notebook Jupyter pour l’ingestion et l’entraînement d’un modèle CNN, ainsi qu’une application Streamlit pour faire des prédictions sur de nouvelles radiographies.

## Contenu du projet

- Notebook : [workspace/notebooks/pneum-detect.ipynb](workspace/notebooks/pneum-detect.ipynb)
  - ingestion des images depuis le dataset source,
  - transformation en dataset Parquet,
  - nettoyage et préparation des données,
  - entraînement d’un modèle CNN,
  - évaluation et sauvegarde des métriques.

- Application Streamlit : [app.py](app.py)
  - chargement du modèle entraîné,
  - upload d’une image radiographique,
  - prétraitement de l’image,
  - prédiction de la présence de pneumonie.

## Prérequis

Avant de lancer le projet, il faut installer les dépendances Python suivantes :

```bash
pip install streamlit tensorflow numpy pandas pillow matplotlib pyspark scikit-learn
```

## Exécution du notebook

Ouvrir le notebook dans Jupyter ou VS Code et exécuter les cellules dans l’ordre.

```bash
jupyter notebook workspace/notebooks/pneum-detect.ipynb
```

## Exécution de l’application Streamlit

Depuis la racine du projet :

```bash
streamlit run app.py
```

L’application sera disponible dans votre navigateur à l’adresse indiquée par Streamlit.

## Utilisation

1. Exécuter le notebook pour entraîner le modèle et générer les fichiers dans les dossiers models/ et artifacts/.
2. Lancer l’application Streamlit.
3. Uploader une image de radiographie.
4. Consulter la prédiction et le niveau de confiance.

## Docker (optionnel)

Un environnement Docker peut être utilisé pour exécuter l’application plus facilement.

### Construire l’image

```bash
docker build -t pneumonia-app .
```

### Lancer le conteneur

```bash
docker run -p 8501:8501 pneumonia-app
```

Ensuite, ouvrir l’URL suivante :

```text
http://localhost:8501
```

## Structure principale

```text
app.py
workspace/notebooks/pneum-detect.ipynb
models/
artifacts/
data/
```

### Release

```text
dev
 ↓
main
```

---

# Workflow Rules

- Never commit directly to `main`.
- Never develop directly on `dev`.
- One functionality = one branch.
- Create feature branches from `dev`.
- Merge feature branches into `dev` only after successful testing.
- Merge `dev` into `main` only when preparing a stable release.
- Delete feature branches after merge when they are no longer needed.

---

# Visual Summary

```text
                 ┌─────────────────┐
                 │      main       │
                 │ Stable Release  │
                 └────────┬────────┘
                          ▲
                          │
                    Merge Release
                          │
                 ┌────────┴────────┐
                 │       dev       │
                 │ Integration     │
                 └────────┬────────┘
                          ▲
       ┌──────────────────┼──────────────────┐
       │                  │                  │
       │                  │                  │
┌──────┴──────┐   ┌───────┴───────┐   ┌──────┴──────┐
│ dev/login   │   │ dev/export    │   │ dev/report  │
└─────────────┘   └───────────────┘   └─────────────┘

        Develop → Test → Merge to dev → Release to main
```
