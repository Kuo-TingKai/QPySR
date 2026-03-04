"""
QM data generation for symbolic regression.
Provides psi(x), psi''(x), V(x) and target y (e.g. energy E) in units hbar=m=omega=1.
"""

import numpy as np


def make_qho_data(
    x_min: float = -3.0,
    x_max: float = 3.0,
    n_points: int = 300,
    E: float = 0.5,
) -> tuple[np.ndarray, np.ndarray]:
    """
    1D QHO ground state: H*psi = (-0.5*d^2/dx^2 + 0.5*x^2)*psi = E*psi, E=0.5.

    Returns
    -------
    X : np.ndarray shape (n_points, 3)
        Columns: [psi, psi_dx2, V] (wavefunction, 2nd derivative, potential).
    y : np.ndarray shape (n_points,)
        Target constant E; SR should find (H*psi)/psi = E.
    """
    x = np.linspace(x_min, x_max, n_points).reshape(-1, 1)
    # Ground state: psi \propto exp(-x^2/2)  =>  psi'' = (x^2 - 1) * psi
    psi = np.exp(-(x**2) / 2)
    psi_dx2 = (x**2 - 1) * psi
    V = 0.5 * x**2

    X = np.hstack([psi, psi_dx2, V])
    y = np.full((n_points,), E, dtype=float)
    return X, y.flatten()
