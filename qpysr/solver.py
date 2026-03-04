"""
QM-aware symbolic regression solver built on PySR.
Feature engineering (psi, psi'', V) so PySR searches for H*psi = E*psi.
"""

from pysr import PySRRegressor


class QMSymbolicRegressor(PySRRegressor):
    """
    Symbolic regression for quantum operator equations (extends PySR).
    Defaults: learn (H*psi)/psi = E from features [psi, psi_dx2, V].
    """

    def __init__(
        self,
        niterations: int = 40,
        binary_operators: tuple[str, ...] = ("+", "-", "*", "/"),
        unary_operators: tuple[str, ...] = ("neg",),
        variable_names: tuple[str, ...] = ("psi", "psi_dx2", "V"),
        **kwargs,
    ):
        # QM: e.g. -0.5*psi_dx2/psi + V = E
        super().__init__(
            niterations=niterations,
            binary_operators=list(binary_operators),
            unary_operators=list(unary_operators),
            variable_names=list(variable_names),
            model_selection=kwargs.pop("model_selection", "best"),
            **kwargs,
        )
