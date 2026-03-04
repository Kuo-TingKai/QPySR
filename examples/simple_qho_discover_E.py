"""
Simplest example: discover energy E from QHO data.
H*psi = (-0.5*psi'' + V*psi) = E*psi => fit y = E (0.5) from [psi, psi_dx2, V].
Run from repo root: python examples/simple_qho_discover_E.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from qpysr import make_qho_data, QMSymbolicRegressor  # noqa: E402


def main():
    # 1. Generate QHO ground-state data: X = [psi, psi_dx2, V], y = E = 0.5
    X, y = make_qho_data(n_points=300)
    print("Data: X columns = [psi, psi_dx2, V], y = E (constant 0.5)")
    print("Shape X:", X.shape, "y:", y.shape)

    # 2. Fit QM symbolic regression (PySR under the hood)
    model = QMSymbolicRegressor(niterations=40)
    model.fit(X, y)

    # 3. Show discovered formula (should be ~0.5 or equivalent)
    discovered = model.sympy()
    print("\nDiscovered formula for E:")
    print(discovered)
    print("\nExpected: constant 0.5 (i.e. (H*psi)/psi = E for ground state).")


if __name__ == "__main__":
    main()
