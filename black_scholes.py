"""
Modèle de Black-Scholes : prix d'options européennes et grecques.

Notations :
    S     : prix du sous-jacent aujourd'hui
    K     : strike
    T     : maturité (en années)
    r     : taux sans risque (continu)
    sigma : volatilité annuelle

À FAIRE TOI-MÊME : remplace chaque `raise NotImplementedError` par ton code.
Lance `pytest` pour vérifier. Chaque formule doit être démontrée dans
docs/derivations.md — c'est cette partie qui prouve ton niveau en maths.
"""

import numpy as np
from scipy.stats import norm


def d1(S, K, T, r, sigma):
    """d1 = [ln(S/K) + (r + sigma²/2) T] / (sigma √T)"""
    raise NotImplementedError


def d2(S, K, T, r, sigma):
    """d2 = d1 - sigma √T"""
    raise NotImplementedError


def call_price(S, K, T, r, sigma):
    """Prix d'un call européen : C = S N(d1) - K e^{-rT} N(d2)"""
    raise NotImplementedError


def put_price(S, K, T, r, sigma):
    """Prix d'un put européen (à retrouver via la parité call-put)."""
    raise NotImplementedError


# ---------- Grecques (à dériver à la main dans derivations.md) ----------

def delta(S, K, T, r, sigma, option="call"):
    """∂V/∂S"""
    raise NotImplementedError


def gamma(S, K, T, r, sigma):
    """∂²V/∂S² (identique pour call et put — à justifier)"""
    raise NotImplementedError


def vega(S, K, T, r, sigma):
    """∂V/∂sigma (identique pour call et put — à justifier)"""
    raise NotImplementedError


def theta(S, K, T, r, sigma, option="call"):
    """∂V/∂t (par an)"""
    raise NotImplementedError


def rho(S, K, T, r, sigma, option="call"):
    """∂V/∂r"""
    raise NotImplementedError
