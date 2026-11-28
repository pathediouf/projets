# Pipeline ETL de données du trafic autoroutier avec Apache Airflow

## Présentation du projet

Ce projet consiste à développer un pipeline ETL (Extract, Transform, Load) automatisé à l'aide d'**Apache Airflow**, afin de consolider les données de trafic routier provenant de différents postes de péage.

Dans ce scénario, une entreprise spécialisée dans l'analyse de données est chargée de contribuer à la décongestion des autoroutes nationales en analysant les données de circulation collectées auprès de plusieurs opérateurs de péage.

Chaque opérateur utilisant un système informatique et des formats de fichiers différents, l'objectif est de collecter, standardiser et regrouper ces données dans un fichier unique avant de les charger dans une zone de staging (Staging Area).

## Objectifs du projet

L'objectif principal est de concevoir un DAG (Directed Acyclic Graph) avec Apache Airflow permettant d'automatiser les opérations suivantes :

- Extraire les données à partir d'un fichier CSV.
- Extraire les données à partir d'un fichier TSV.
- Extraire les données à partir d'un fichier à largeur fixe (Fixed-Width).
- Transformer et standardiser les données extraites.
- Consolider les différents jeux de données dans un fichier unique.
- Charger les données transformées dans une zone de staging (Staging Area).

## Pipeline ETL

Le pipeline repose sur trois étapes principales :

### 1. Extraction (Extract)

- Lecture des données de trafic autoroutier depuis des fichiers CSV.
- Lecture des données depuis des fichiers TSV.
- Extraction des enregistrements à partir de fichiers à largeur fixe (Fixed-Width).

### 2. Transformation (Transform)

- Traitement des différents jeux de données extraits.
- Standardisation de la structure des données.
- Consolidation des jeux de données dans un format unifié.

### 3. Chargement (Load)

- Génération d'un fichier de sortie consolidé.
- Chargement des données transformées dans la zone de staging (Staging Area).

## Architecture du workflow

Le fonctionnement général du pipeline est représenté comme suit :

```text
       Fichier CSV
           |
       Fichier TSV
           |
   Fichier Fixed-Width
           |
           v
       EXTRACTION
           |
           v
      TRANSFORMATION
           |
           v
   CONSOLIDATION DES DONNÉES
           |
           v
      STAGING AREA
```

## Technologies et outils utilisés

- **Python** : langage utilisé pour l'extraction et la transformation des données.
- **Apache Airflow** : orchestration des workflows et gestion des DAGs.
- **CSV / TSV / Fixed-Width** : formats des fichiers sources.
- **ETL** : processus d'intégration et de traitement des données.

## Compétences développées

À travers ce projet, j'ai développé des compétences pratiques dans les domaines suivants :

- Création et gestion de DAGs avec Apache Airflow.
- Manipulation de différents formats de fichiers.
- Mise en œuvre de processus ETL.
- Transformation et consolidation des données.
- Orchestration et automatisation des pipelines de données.

## Contexte 

Ce projet a été réalisé dans le cadre de la formation **IBM Data Engineering Professional Certificate** sur Coursera.
