# Web Scraping et Pipeline ETL – Les 10 plus grandes banques mondiales

## Présentation du projet

Ce projet consiste à développer un pipeline ETL (Extract, Transform, Load) automatisé avec Python afin de collecter et de traiter des informations sur les **10 plus grandes banques du monde, classées selon leur capitalisation boursière (Market Capitalization)**.

L'objectif est d'extraire les données bancaires depuis une page Wikipédia, de convertir les valeurs de capitalisation boursière exprimées en dollars américains (USD) en livres sterling (GBP), euros (EUR) et roupies indiennes (INR), à partir des taux de change fournis dans un fichier CSV, puis de stocker les données traitées dans un fichier CSV et une base de données SQLite.

Le pipeline est conçu pour être exécuté périodiquement, notamment à la fin de chaque trimestre financier, afin de générer des rapports actualisés.

## Objectifs du projet

Les principaux objectifs de ce projet sont les suivants :

- Extraire des données depuis une page Web à l'aide des techniques de Web Scraping.
- Récupérer les taux de change à partir d'un fichier CSV.
- Transformer les valeurs de capitalisation boursière dans plusieurs devises.
- Enregistrer les données traitées dans un fichier CSV.
- Charger le jeu de données transformé dans une base de données SQLite.
- Exécuter des requêtes SQL pour analyser les données stockées.
- Mettre en place un mécanisme de journalisation (Logging) pour suivre les différentes étapes d'exécution du pipeline ETL.

## Pipeline ETL

Le pipeline repose sur trois étapes principales :

### 1. Extraction (Extract)

- Collecte des données depuis la page Wikipédia présentant les plus grandes banques mondiales.
- Extraction des noms des banques et de leurs capitalisations boursières en USD.
- Récupération des taux de change depuis le fichier CSV fourni.
- Stockage des données extraites dans un DataFrame Pandas.

### 2. Transformation (Transform)

- Conversion des capitalisations boursières exprimées en USD vers les devises suivantes :
  - GBP (Livre sterling).
  - EUR (Euro).
  - INR (Roupie indienne).
- Arrondissement des valeurs converties à deux décimales.
- Génération d'un jeu de données final contenant les valeurs dans les différentes devises.

### 3. Chargement (Load)

- Exportation des données transformées vers un fichier CSV : `Largest_banks_data.csv`.
- Stockage du jeu de données dans une base SQLite nommée `Banks.db`.
- Création d'une table de base de données nommée `Largest_banks`.

## Technologies et outils utilisés

- **Python** : langage principal utilisé pour le développement du pipeline.
- **Pandas** : manipulation et transformation des données.
- **BeautifulSoup** : extraction des données depuis le contenu HTML des pages Web.
- **Requests** : envoi de requêtes HTTP pour récupérer le contenu des pages Web.
- **SQLite3** : création et gestion de la base de données.
- **SQL** : interrogation et analyse des données stockées.
- **Logging** : suivi de l'exécution et journalisation des différentes étapes du pipeline.

## Structure du projet

```text
banks-project/
│
├── banks_project.py
├── Largest_banks_data.csv
├── Banks.db
├── code_log.txt
└── README.md
```

## Jeu de données final (Output Dataset)

Le jeu de données final contient les attributs suivants :

| Colonne | Description |
|---|---|
| Name | Nom de la banque |
| MC_USD_Billion | Capitalisation boursière en milliards USD |
| MC_GBP_Billion | Capitalisation boursière en milliards GBP |
| MC_EUR_Billion | Capitalisation boursière en milliards EUR |
| MC_INR_Billion | Capitalisation boursière en milliards INR |

## Base de données et analyse SQL

Les données transformées sont stockées dans une base de données SQLite avec les caractéristiques suivantes :

- **Base de données :** `Banks.db`
- **Table :** `Largest_banks`

Des requêtes SQL sont exécutées afin de récupérer et d'analyser les informations contenues dans cette table.

## Journalisation et suivi de l'exécution (Logging)

Un mécanisme de journalisation est mis en place à l'aide de la fonction `log_progress()`.

Les différentes étapes d'exécution du pipeline sont enregistrées dans le fichier `code_log.txt`. Cela permet de suivre la progression du traitement et de vérifier que chaque étape du processus ETL a bien été exécutée.

## Compétences développées

À travers ce projet, j'ai développé des compétences pratiques dans les domaines suivants :

- Programmation Python et structuration du code en fonctions.
- Web Scraping et extraction de données HTML.
- Conception et mise en œuvre de pipelines ETL.
- Manipulation et transformation des données avec Pandas.
- Conversion de devises et traitement de données financières.
- Gestion de bases de données SQLite et interrogation avec SQL.
- Manipulation de fichiers CSV.
- Journalisation et suivi de l'exécution des traitements.
- Automatisation des processus de traitement de données.

## Contexte académique

Ce projet a été réalisé dans le cadre de la formation **IBM Data Engineering Professional Certificate** sur Coursera.
