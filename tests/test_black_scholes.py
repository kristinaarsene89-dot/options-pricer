"""
Tests du module Black-Scholes. Lance : pytest -v
Valeurs de référence : S=100, K=100, T=1, r=5 %, sigma=20 %.
"""

import numpy as np
import pytest

from pricer.black_scholes import (
    call_price, put_price, delta, gamma, vega, theta, rho,
)

S, K, T, r, SIGMA = 100.0, 100.0, 1.0, 0.05, 0.20


def test_call_reference_value():
    assert call_price(S, K, T, r, SIGMA) == pytest.approx(10.4506, abs=1e-4)


def test_put_reference_value():
    assert put_price(S, K, T, r, SIGMA) == pytest.approx(5.5735, abs=1e-4)


@pytest.mark.parametrize("strike", [80, 100, 120])
def test_put_call_parity(strike):
    lhs = call_price(S, strike, T, r, SIGMA) - put_price(S, strike, T, r, SIGMA)
    rhs = S - strike * np.exp(-r * T)
    assert lhs == pytest.approx(rhs, abs=1e-10)


def test_call_delta_reference():
    assert delta(S, K, T, r, SIGMA, "call") == pytest.approx(0.6368, abs=1e-4)


def test_delta_call_minus_put_equals_one():
    assert delta(S, K, T, r, SIGMA, "call") - delta(S, K, T, r, SIGMA, "put") == pytest.approx(1.0)


# Vérifie tes grecques analytiques contre des différences finies
H = 1e-4

def test_gamma_matches_finite_difference():
    fd = (call_price(S + H, K, T, r, SIGMA) - 2 * call_price(S, K, T, r, SIGMA)
          + call_price(S - H, K, T, r, SIGMA)) / H**2
    assert gamma(S, K, T, r, SIGMA) == pytest.approx(fd, rel=1e-3)


def test_vega_matches_finite_difference():
    fd = (call_price(S, K, T, r, SIGMA + H) - call_price(S, K, T, r, SIGMA - H)) / (2 * H)
    assert vega(S, K, T, r, SIGMA) == pytest.approx(fd, rel=1e-4)


def test_theta_matches_finite_difference():
    # theta = dV/dt = -dV/dT
    fd = -(call_price(S, K, T + H, r, SIGMA) - call_price(S, K, T - H, r, SIGMA)) / (2 * H)
    assert theta(S, K, T, r, SIGMA, "call") == pytest.approx(fd, rel=1e-4)


def test_rho_matches_finite_difference():
    fd = (call_price(S, K, T, r + H, SIGMA) - call_price(S, K, T, r - H, SIGMA)) / (2 * H)
    assert rho(S, K, T, r, SIGMA, "call") == pytest.approx(fd, rel=1e-4)
