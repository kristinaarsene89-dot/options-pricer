# Options Pricer — Black-Scholes, arbre binomial, Monte-Carlo

Projet personnel de finance quantitative : implémentation et comparaison de trois méthodes de valorisation d'options européennes, calcul des grecques et extraction de la volatilité implicite sur données de marché.

Chaque méthode est accompagnée de sa **démonstration mathématique** (voir [`docs/derivations.md`](docs/derivations.md)).

## Contenu

| Module | Statut | Description |
|---|---|---|
| `black_scholes.py` | 🚧 en cours | Formule fermée, parité call-put, grecques analytiques |
| `binomial.py` | ⏳ à venir | Arbre de Cox-Ross-Rubinstein, convergence vers Black-Scholes |
| `monte_carlo.py` | ⏳ à venir | Simulation, intervalles de confiance, réduction de variance |
| `implied_vol.py` | ⏳ à venir | Volatilité implicite (Newton-Raphson), surface de volatilité |

## Installation

```bash
pip install -r requirements.txt
pytest
```

## Résultats

_(graphiques de convergence et surface de volatilité à venir)_

## Auteure

[Ton nom] — [lien LinkedIn]
