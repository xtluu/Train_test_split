# train_test_split

La fonction train_test_split() permet de diviser un jeu de données (dataset) en deux sous-ensembles :
1. L'ensemble d'entraînement (Training set)
2. L'ensemble de test (Testing set)

<div align="center">
   <img src="img/img0.png" style="width:600px; height:auto;"/>
</div>

---

## 📖 Table des matières

* [Présentation](#-présentation)
* [Pourquoi l'utiliser](#-pourquoi-utiliser-)
* [Fonctionnement interne](#️-fonctionnement-interne)
* [Division des données](#-comment-les-données-sont-elles-divisées)
* [Le paramètre stratify](#️-le-paramètre-stratify)
* [Prérequis](#-prérequis)
* [Exécution](#-exécution)
* [Documentation](#-documentation)
* [Nettoyage](#-nettoyage)

---

## 📊 Présentation

Ce projet consiste à réimplémenter une version simplifiée de la fonction `train_test_split()` de la bibliothèque **Scikit-learn**, en utilisant Python et NumPy, afin de comprendre son fonctionnement et la logique de division aléatoire d'un jeu de données en deux sous-ensembles :

- **Ensemble d'entraînement (Training set)** : utilisé pour entraîner le modèle.
- **Ensemble de test (Testing set)** : utilisé pour évaluer ses performances sur de nouvelles données.

### ✨ Points clés

* Comprendre le fonctionnement de train_test_split().
* Étudier l'impact des paramètres random_state et stratify.
* Comprendre l'influence de la répartition des données sur les performances du modèle (Underfitting / Overfitting).

---

## 🤔 Pourquoi utiliser ?

<div align="center">
   <img src="img/img1.png" style="width:600px; height:auto;"/>
</div>

Parce que si l'on ne divise pas correctement les données avant d'entraîner un modèle d'intelligence artificielle, on risque de rencontrer deux problèmes :

**1. Overfitting (surapprentissage) :**
- Le modèle obtient de très bonnes performances sur les données d'entraînement, mais de mauvaises performances sur les données de test.
- Il perd sa capacité à généraliser et à faire des prédictions fiables sur de nouvelles données.
- Il apprend trop précisément les caractéristiques des données d'entraînement, y compris leurs particularités et leur bruit.

**2. Underfitting (sous-apprentissage) :**
- Le modèle obtient de mauvaises performances aussi bien sur les données d'entraînement que sur les données de test.
- Il n'arrive pas à apprendre suffisamment pour faire de bonnes prédictions sur de nouvelles données.
- Il ne parvient pas à capturer correctement les relations et les tendances présentes dans les données d'entraînement.

---

## ⚙️ Fonctionnement interne

<div align="center">
   <img src="img/img2.png" style="width:600px; height:auto;"/>
</div>

On peut simplifier le fonctionnement interne de `train_test_split` en 6 étapes principales :

**1. Vérification des paramètres fondamentaux**
- Vérifier que les paramètres fournis sont valides et compatibles entre eux afin d'éviter les erreurs pendant l'exécution du programme.

**2. Calcul du nombre d'échantillons**
- Déterminer le nombre total d'échantillons disponibles.
- Calculer le nombre d'échantillons à attribuer aux ensembles d'entraînement et de test en fonction des paramètres `test_size` et `train_size`.

**3. Stratification des échantillons (option avec le paramètre `stratify`)**
- Permet de conserver la proportion des différentes classes dans les ensembles d'entraînement et de test.
- Garantit ainsi une distribution des classes similaire entre les deux ensembles, dans la mesure du possible.

**4. Mélange des échantillons (option avec le paramètre `shuffle`)**
- Permet de mélanger aléatoirement les échantillons avant de les diviser.
- Évite de conserver systématiquement l'ordre initial des données.

**5. Division des données (Split)**
- Diviser les données en deux ensembles : entraînement (*training*) et test (*testing*).
- Respecter les proportions définies par les paramètres `test_size` et `train_size`.

**6. Retour des résultats (Return)**
- Retourner les quatre ensembles de données :
  - `X_train` : caractéristiques destinées à l'entraînement.
  - `X_test` : caractéristiques destinées au test.
  - `y_train` : étiquettes destinées à l'entraînement.
  - `y_test` : étiquettes destinées au test.

---

## 🌗 Comment les données sont-elles divisées ?

<div align="center">
   <img src="img/img3.png" style="width:600px; height:auto;"/>
</div>

En général, une répartition de **80 % pour l'entraînement (*training*) et 20 % pour le test (*testing*)** constitue un point de départ courant.

Cette répartition permet de fournir suffisamment de données au modèle pour apprendre, tout en conservant une partie des données pour évaluer sa capacité à généraliser sur de nouvelles données.

Cependant, cette proportion peut varier selon la taille du jeu de données et les besoins du projet.

### Direction de la division selon les paramètres

La manière dont les échantillons sont sélectionnés dépend principalement des paramètres `shuffle` et `stratify`.

**1. Avec `shuffle=True` (valeur par défaut) :**
- Les échantillons sont mélangés aléatoirement avant la division.
- 80 % des échantillons sont attribués à l'ensemble d'entraînement.
- 20 % des échantillons sont attribués à l'ensemble de test.

**2. Avec `shuffle=False` :**
- Les échantillons conservent leur ordre initial.
- Les 80 % premiers échantillons sont attribués à l'ensemble d'entraînement.
- Les 20 % derniers échantillons sont attribués à l'ensemble de test.

**3. Avec `stratify=y` :**
- La division conserve approximativement la proportion de chaque classe dans les deux ensembles.
- Les échantillons sont répartis de manière à préserver la distribution des classes.
- La stratification nécessite `shuffle=True`.

---

## ⚖️ Le paramètre **Stratify**

<div align="center">
   <img src="img/img4.png" style="width:600px; height:auto;"/>
</div>

- Permet de conserver la proportion de chaque classe entre les ensembles d'entraînement (*training*) et de test (*testing*).
- Évite qu'une classe soit sous-représentée ou absente dans l'un des deux ensembles.
- On peut simplifier son fonctionnement en 6 étapes :

**1. Déterminer le nombre d'échantillons à répartir**
- Identifier le nombre total d'échantillons appartenant à chaque classe.

**2. Calculer la répartition théorique**
- Calculer le nombre idéal d'échantillons à attribuer à chaque classe dans les ensembles d'entraînement et de test, en fonction de leurs proportions initiales.

**3. Arrondir les résultats à l'entier inférieur**
- Convertir les nombres théoriques en nombres entiers en arrondissant à l'inférieur.

**4. Déterminer les restes décimaux les plus élevés**
- Comparer les parties décimales des résultats afin d'identifier les classes prioritaires pour la distribution des échantillons restants.

**5. Distribuer les échantillons restants**
- Ajouter les échantillons manquants aux classes ayant les plus grands restes décimaux afin de respecter le nombre total d'échantillons prévu.

**6. Finaliser la répartition**
- Construire les ensembles d'entraînement et de test en respectant les proportions de chaque classe.

---

## 🚩 Prérequis

### 1. Installation l'environnement et des dépendances:

```bash
# Générer les fichiers de configuration
make config

# Installation l'environnement
python3 -m venv myenv
source myenv/bin/activate

# Installation des dépendances
make requirements
```

### 2. Configuration des variables d’environnement 

⚠️ Le projet nécessite les fichiers de configuration suivants:

| Fichier         | Utilisation dans le projet                                                          |
| --------------- | ----------------------------------------------------------------------------------- |
| `.env`          | Contient les variables d’environnement utilisées par les conteneurs.                |
| `database.init` | Contient les informations nécessaires à la connexion au serveur de base de données. |

### 3. Construire et démarrer les conteneurs PostgreSQL et pgAdmin

```bash
make up
```

---

## 🚀 Exécution

Une fois l'environnement virtuel activé et les dépendances installées, lancez le programme avec :

```bash
python3 src/main.py
```

---

## 📚 Documentation

- https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
- https://stackoverflow.com/questions/13610074/is-there-a-rule-of-thumb-for-how-to-divide-a-dataset-into-training-and-validatio
- https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets#training_validation_and_test_sets
- https://realpython.com/train-test-split-python-data/
- https://datascientist.fr/blog/tutoriel-python-divisez-votre-dataset-avec-train-test-split
- https://fr.moonbooks.org/Articles/Comment-melanger-aleatoirement-les-lignes-dune-dataframe-avec-pandas-/

---

## 🧹 Nettoyage

### Quitter l'environnement virtuel

Pour quitter l'environnement virtuel Python `myenv`, exécutez :

```bash
deactivate
```

### Supprimer les conteneurs et l'environnement virtuel

Pour supprimer les conteneurs ainsi que l'environnement virtuel du projet, exécutez :

```bash
make clean
```

---

<div align="center">

**Réalisé par Tien LUU**

[⬆ Back to Top](#-table-des-matières)

</div>
