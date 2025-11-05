# HomeWork.py 

## Description

Ce programme interactif en Python permet d’analyser des **sources d’information** (une ou deux sources) en calculant :

* la **quantité d'information** de chaque symbole,
* l’**entropie** d’une source,
* l’**entropie conjointe** entre deux sources,
* l’**entropie conditionnelle moyenne**,
* et l’**information mutuelle** entre deux sources.

Il s’appuie sur les formules de la théorie de l’information de **Claude Shannon**.

---

## Fonctionnalités principales

### Pour une seule source :

* Entrée des probabilités des symboles (somme = 1).
* Calcul :

  * Quantité d’information de chaque symbole : `I(xi) = log₂(1/pi)`
  * Entropie de la source : `H(X) = Σ pi·log₂(1/pi)`

### Pour deux sources :

* Choix d’indépendance ou non des sources.
* Calcul automatique :

  * des probabilités conjointes `P(X,Y)`
  * des probabilités conditionnelles `P(X|Y)` ou `P(Y|X)`
* Calcul possible selon différentes **lois** :

  * **Entropie conjointe** :
    `H(X,Y) = Σ P(X,Y)·log₂(1/P(X,Y))`
    ou équivalents avec H(X), H(Y|X), I(X,Y)
  * **Entropie conditionnelle moyenne** :
    `H(X|Y) = Σ P(X,Y)·log₂(1/P(X|Y))`
  * **Information mutuelle** :
    `I(X,Y) = Σ P(X,Y)·log₂(P(X,Y)/(P(X)·P(Y)))`

---

##  Exécution

### Menu principal

```
1 - une source
2 - deux sources
0 - exit
```

#### Exemple d’utilisation :

1. Choisir `1` → calculer l’entropie d’une seule source.
2. Choisir `2` → saisir les probabilités de deux sources et déterminer :

   * si elles sont **indépendantes** ou non ;
   * les **probabilités conditionnelles** correspondantes ;
   * puis le type de calcul à effectuer.

---

## 🧠 Structure du code

### Fonctions principales :

| Fonction                                 | Description                                        |
| ---------------------------------------- | -------------------------------------------------- |
| `getSrc()`                               | Récupère les probabilités d’une source.            |
| `calcQinfo(p)`                           | Calcule la quantité d’information d’un symbole.    |
| `calcEntopy(src)`                        | Calcule l’entropie d’une source.                   |
| `calcEntropyConjointe(...)`              | Calcule l’entropie conjointe entre deux sources.   |
| `calcEntropieConditionnelleMoyenne(...)` | Calcule l’entropie conditionnelle moyenne.         |
| `calcInformationMutuelle(...)`           | Calcule l’information mutuelle entre deux sources. |
| `traitementUneSource(...)`               | Traiter une source                                 |
| `traitementDeuxSource(...)`              | Traiter deux source                                |
| `main()`                                 | Menu principal du programme.                       |

---

##  Exemple rapide

### Source unique :

```
combien de symboles dans la source: 3
entrer la probabilité X1: 0.5
entrer la probabilité X2: 0.3
entrer la probabilité X3: 0.2
```

→ `H(X) = 1.485 bits/symbole`

### Deux sources indépendantes :

```
Source X: [0.4, 0.6]
Source Y: [0.5, 0.5]
```

→ `H(X,Y) = H(X) + H(Y) = 1.971 bits/symbole`

---

##  Auteur

Projet développé dans le cadre d’un **devoir sur la théorie de l’information**.
Auteur : *Abdou Kr.*

---

##  Licence

Ce projet est libre d’utilisation à des fins éducatives.
