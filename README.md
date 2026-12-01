# 🗑️ Poubelle intelligente – Projet IoT et Intelligence artificielle

## 1. Présentation du projet

Ce projet consiste à concevoir une poubelle intelligente associant l'Internet des objets (IoT) et l'intelligence artificielle (IA).

Le système permet de mesurer automatiquement le niveau de remplissage d'une poubelle, de commander l'ouverture de son couvercle et de signaler lorsqu'elle atteint un niveau de remplissage élevé.

Une partie basée sur l'apprentissage automatique permet également d'étudier et de prédire l'évolution du niveau de remplissage.

## 2. Objectifs du projet

- Mesurer automatiquement le niveau de remplissage.
- Détecter la présence d'une main pour commander l'ouverture du couvercle.
- Automatiser l'ouverture et la fermeture du couvercle.
- Déclencher une alerte lorsque le niveau de remplissage atteint 80 %.
- Exploiter les données à l'aide de modèles d'apprentissage automatique.
- Prédire le niveau de remplissage une heure à l'avance.

## 3. Matériel utilisé

- **ESP32** : carte électronique de commande.
- **Deux capteurs ultrasoniques HC-SR04** : mesure du remplissage et détection de la main.
- **Servomoteur SG90** : ouverture et fermeture du couvercle.
- **LED rouge** : signalisation visuelle.
- **Buzzer** : signalisation sonore.
- **Résistance de 220 Ω** : protection de la LED.

## 4. Technologies utilisées

- **Arduino / C++** : programmation de l'ESP32.
- **Wokwi** : simulation du circuit électronique.
- **Python** : traitement et analyse des données.
- **Pandas et NumPy** : manipulation des données.
- **Scikit-learn** : développement des modèles d'apprentissage automatique.
- **Matplotlib** : visualisation des résultats.

## 5. Fonctionnement du système IoT

1. Le premier capteur ultrasonique mesure la distance entre le capteur et les déchets.
2. Le niveau de remplissage est calculé à partir de cette distance.
3. Le deuxième capteur détecte la présence d'une main.
4. Lorsqu'une main est détectée, le servomoteur ouvre automatiquement le couvercle.
5. Lorsque le niveau de remplissage atteint 80 %, la LED rouge et le buzzer signalent une alerte.

## 6. Partie Intelligence artificielle

La partie IA consiste à développer des modèles d'apprentissage automatique capables de prédire le niveau de remplissage de la poubelle une heure à l'avance.

Deux modèles sont étudiés :

- La régression linéaire (Linear Regression).
- La forêt aléatoire (Random Forest).

Les modèles sont entraînés et évalués à l'aide d'indicateurs de performance, notamment le MAE et le coefficient de détermination R².

**Remarque :** les premières expérimentations reposent sur des données simulées. Les performances obtenues ne représentent donc pas encore une validation sur des mesures réelles issues d'une poubelle physique.

## 7. Structure du dépôt

- `sketch.ino` : programme de commande de l'ESP32.
- `diagram.json` : description du circuit électronique dans Wokwi.
- `libraries.txt` : bibliothèque nécessaire à la simulation.
- `donnees_poubelle.csv` : jeu de données utilisé pour les expérimentations.
- `poubelle_intelligente_IA.ipynb` : notebook Python consacré à l'analyse des données, à l'entraînement et à l'évaluation des modèles.

## 8. État du projet

Le projet est un prototype en cours de développement. Il comprend une simulation électronique sous Wokwi et une première expérimentation de modèles d'apprentissage automatique à partir de données simulées.

Des essais avec des mesures réelles permettront de poursuivre la validation du système et des prédictions.

## 9. Auteur

**PAPAKADYBA**

Projet académique – IoT et Intelligence artificielle.