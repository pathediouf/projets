# TP1 – Création et manipulation d'une base de données hospitalière

## Présentation du projet

Ce projet consiste à concevoir et manipuler une base de données relationnelle destinée à gérer les informations d'un hôpital.

Réalisé dans le cadre d'un travail pratique de base de données, il porte sur la création d'une structure relationnelle permettant de gérer les différents services hospitaliers, les chambres, le personnel médical, les patients, les hospitalisations ainsi que les relations entre médecins et patients.

L'objectif est de mettre en pratique les principaux concepts du langage SQL à travers les différentes étapes de conception, de création, de manipulation et d'interrogation d'une base de données.

## Objectifs du TP

- Créer et configurer des tablespaces et des utilisateurs sous Oracle.
- Définir les tables et leurs relations à partir d'un schéma relationnel.
- Identifier et implémenter les clés primaires et étrangères.
- Définir des contraintes d'intégrité pour garantir la cohérence des données.
- Manipuler les données à l'aide des commandes SQL.
- Effectuer des mises à jour et des suppressions d'enregistrements.
- Réaliser des requêtes SQL impliquant des jointures, des sous-requêtes et des fonctions d'agrégation.

## Modèle de données

La base de données hospitalière est constituée des relations suivantes :

| Table | Description |
|---|---|
| SERVICE | Informations sur les services hospitaliers |
| CHAMBRE | Gestion des chambres et des lits |
| EMPLOYE | Informations sur le personnel |
| MEDECIN | Spécialités médicales |
| INFIRMIER | Informations sur les infirmiers et leurs affectations |
| PATIENT | Informations sur les patients |
| HOSPITALISATION | Gestion des hospitalisations |
| SOIGNE | Association entre patients et médecins |

## Travaux réalisés

### 1. Administration et création de la base de données

- Création des tablespaces permanents et temporaires.
- Création d'un utilisateur Oracle.
- Attribution des tablespaces et des privilèges nécessaires.

### 2. Langage de définition de données (DDL)

- Création des tables à partir du schéma relationnel.
- Définition des clés primaires et étrangères.
- Mise en place des contraintes d'intégrité : NOT NULL, CHECK et autres contraintes.
- Ajout, modification, renommage et suppression de colonnes.
- Modification des propriétés des attributs.

### 3. Langage de manipulation de données (DML)

- Insertion des données dans les différentes tables.
- Mise à jour des informations relatives aux services et au personnel.
- Modification des salaires des infirmiers selon leur rotation.
- Suppression d'enregistrements et analyse des violations de contraintes d'intégrité.

### 4. Langage d'interrogation de données (SQL)

Réalisation de requêtes permettant notamment de :

- Rechercher les patients affiliés à une mutuelle donnée.
- Identifier les patients hospitalisés selon leur service, leur chambre et leur mutuelle.
- Compter les médecins et les spécialités médicales associés à chaque patient.
- Calculer la moyenne des salaires des infirmiers par service.
- Comparer les effectifs d'infirmiers et le nombre de patients hospitalisés par service.
- Identifier les médecins ayant des patients hospitalisés dans chaque service.

## Technologies et outils utilisés

- **Oracle Database** – Système de gestion de base de données relationnelle.
- **Oracle SQL Developer** – Environnement de développement et d'exécution des requêtes SQL.
- **SQL** – Langage de définition, de manipulation et d'interrogation des données.

## Compétences développées

- Conception et structuration de bases de données relationnelles.
- Modélisation des relations entre entités.
- Administration des utilisateurs et des tablespaces Oracle.
- Gestion des clés primaires, clés étrangères et contraintes d'intégrité.
- Manipulation et mise à jour des données avec SQL.
- Requêtes complexes utilisant les jointures, sous-requêtes et fonctions d'agrégation.
- Compréhension et gestion des dépendances entre tables.

## Contexte académique

**Formation :** Master 2 – Traitement des Données et Systèmes d'Information (M2TDSI)  
**Année universitaire :** 2021-2022  
**Nature du projet :** Travaux pratiques – Bases de données relationnelles