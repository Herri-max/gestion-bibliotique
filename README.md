# Gestion de bibliothèque

Application desktop en Python pour gérer les livres et les employés d'une bibliothèque. Elle permet d'organiser le catalogue et le personnel via une interface graphique simple avec sauvegarde locale des données.

## Fonctionnalités

- Authentification / connexion à l'application (`connection.py`)
- Gestion des livres : ajouter, afficher, modifier et supprimer des livres (`Gestion_livres_interface.py`, `livre.py`)
- Gestion des employés : ajouter et gérer les informations du personnel (`Gestion_emploies_interface.py`, `employe.py`)
- Sauvegarde persistante des données dans des fichiers CSV (`livres.csv`, `emploies.csv`)
- Navigation fluide entre les différentes interfaces graphiques (`interface.py`)

## Technologies

- Python (Programmation Orientée Objet - POO)
- Tkinter (Interface graphique)
- Fichiers CSV (Stockage des données)

## Le problème rencontré

Il fallait séparer la logique métier (les classes `Livre` et `Employe`) de l'interface graphique, tout en assurant la sauvegarde et la lecture fiable des données dans des fichiers CSV sans perdre d'informations lors des modifications ou suppressions.

**Solution :** structuration du projet en modules distincts (modèles `livre.py` / `employe.py` et interfaces `Gestion_livres_interface.py` / `Gestion_emploies_interface.py`) et lecture/réécriture complète des fichiers CSV à chaque mise à jour des données.

## Captures d'écran

[Ajoute 2 captures : l'interface de connexion et l'interface de gestion des livres ou des employés]

## Installation

1. Installer Python 3 sur votre ordinateur
2. Cloner le dépôt ou télécharger les fichiers du projet :
   ```bash
   git clone https://github.com
   ```
3. Ouvrir le dossier du projet dans le terminal :
   ```bash
   cd gestion-bibliotique
   ```
4. Lancer l'application principale :
   ```bash
   python main.py
   ```

## Ce que j'ai appris

- Appliquer la Programmation Orientée Objet (POO) en Python avec des classes dédiées
- Créer une interface graphique multi-fenêtres et gérer la navigation
- Manipuler, lire et mettre à jour des fichiers CSV pour stocker des données

## Auteur

Herri Mohamed, étudiant en Développement digital à la CMC Marrakech-Safi  
[GitHub](https://github.com/Herri-max) · [LinkedIn](https://linkedin.com)
