# Démonstrations mathématiques

> C'est **ta** partie : rédige chaque démonstration toi-même, étape par étape.
> Le jury (et les recruteurs en entretien) doivent voir que tu sais refaire ces calculs.
> Écris en LaTeX dans ce fichier Markdown (GitHub affiche les formules entre `$...$` et `$$...$$`).

## 1. Le modèle

- Hypothèses du modèle de Black-Scholes (marché, absence d'arbitrage, volatilité constante…)
- Dynamique du sous-jacent : mouvement brownien géométrique
  $$dS_t = \mu S_t\,dt + \sigma S_t\,dW_t$$
- **À démontrer :** la solution explicite $S_T = S_0 \exp\big((\mu - \tfrac{\sigma^2}{2})T + \sigma W_T\big)$ en appliquant le lemme d'Itô à $\ln S_t$.

## 2. Lemme d'Itô

- Énoncé pour $f(t, S_t)$
- Intuition : pourquoi le terme $\tfrac12 \sigma^2 S^2 \partial_{SS} f$ apparaît ($(dW_t)^2 = dt$)

## 3. L'EDP de Black-Scholes

- Construction du portefeuille couvert : $\Pi = V - \Delta S$
- Application d'Itô à $V(t, S_t)$, choix de $\Delta = \partial_S V$ pour éliminer l'aléa
- Absence d'arbitrage ⇒ $d\Pi = r\Pi\,dt$
- **Résultat à obtenir :**
  $$\partial_t V + \tfrac12 \sigma^2 S^2 \partial_{SS} V + r S \partial_S V - rV = 0$$

## 4. Formule fermée du call

- Approche par l'espérance risque-neutre : $C = e^{-rT}\,\mathbb{E}^{\mathbb{Q}}[(S_T - K)^+]$
- Calcul de l'intégrale ⇒ $C = S_0 N(d_1) - K e^{-rT} N(d_2)$
- Parité call-put : démonstration par arbitrage, puis formule du put

## 5. Les grecques

Pour chacune : la dérivation, puis l'interprétation financière.

- Delta — **astuce clé à démontrer :** $S\,\varphi(d_1) = K e^{-rT} \varphi(d_2)$
- Gamma (et pourquoi il est le même pour le call et le put)
- Vega
- Theta
- Rho

## 6. Vérification numérique

- Comparaison des grecques analytiques avec les différences finies (cf. `tests/`)
- Graphiques : prix et delta en fonction de $S$, pour plusieurs maturités
