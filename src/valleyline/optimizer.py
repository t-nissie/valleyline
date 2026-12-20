import numpy as np
from ase import Atoms
from ase.optimize.bfgs import BFGS
from ase.optimize.optimize import UnitCellFilter

def remove_translations(
    atoms: Atoms,
    scaled_centrosymmetrics: np.ndarray,
    symmetry,
    set_norm: float = -1000.0,
) -> np.ndarray:
    """
    Remove x, y, z translations from displacements relative to a given
    scaled centrosymmetric structure and update ``atoms`` in place.

    Returns scaled displacements with shape ``(N, 3)``.
    """
    sp = atoms.get_scaled_positions()
    if len(sp) != len(scaled_centrosymmetrics):
        raise ValueError(
            "The number of atoms of Atoms and the given scaled centrosymmetric "
            "structure is different."
        )
    displacements = sp - scaled_centrosymmetrics
    displacements = (displacements + 0.5) % 1.0 - 0.5  # within [-0.5, 0.5)
    mean_translation = np.mean(displacements, axis=0)
    new_displacements = (displacements - mean_translation) * symmetry
    if set_norm > 0.0:
        new_displacements = (
            new_displacements * set_norm / np.linalg.norm(new_displacements)
        )
    atoms.set_scaled_positions(scaled_centrosymmetrics + new_displacements)
    return new_displacements


class valleyLineBFGS(BFGS):
    """
    BFGS optimizer implementing the fixed-u constraint (Valley Line Method).
    Fixes the norm of atomic displacements while allowing internal coordinates
    and cell vectors to relax.
    """

    def __init__(self, filteredAtoms, scaled_centrosymmetrics, symmetry, **kwargs):
        self.scaled_centrosymmetrics = scaled_centrosymmetrics
        self.symmetry = symmetry
        displacements = remove_translations(
            filteredAtoms.atoms, self.scaled_centrosymmetrics, self.symmetry
        )
        self.norm = np.linalg.norm(displacements)
        self.unit_vector_n = displacements.ravel() / self.norm
        self.len = self.unit_vector_n.size
        super().__init__(filteredAtoms, **kwargs)
        print("displacements:\n", displacements)
        print(self.norm)
        print("unit_vector_n:\n", self.unit_vector_n.reshape([-1, 3]))
        print(self.len)
        print(filteredAtoms.atoms.get_scaled_positions())

    def step(self, gradient=None):
        gradient = self._get_gradient(gradient)
        optimizable = self.optimizable
        pos = optimizable.get_x()
        dpos, steplengths = self.prepare_step(pos, gradient)
        dpos[: self.len] -= (
            dpos[: self.len] @ self.unit_vector_n
        ) * self.unit_vector_n
        print(dpos.reshape([-1, 3]))
        steplengths = self.optimizable.gradient_norm(dpos)
        dpos = self.determine_step(dpos, steplengths)
        optimizable.set_x(pos + dpos)
        displacements = remove_translations(
            self.atoms.atoms, self.scaled_centrosymmetrics, self.symmetry, self.norm
        )
        norm = np.linalg.norm(displacements)
        self.unit_vector_n = displacements.ravel() / norm
        if isinstance(self.atoms, UnitCellFilter):
            self.dump(
                (
                    self.state.hessian,
                    self.pos0,
                    self.forces0,
                    self.maxstep,
                    self.atoms.orig_cell,
                )
            )
        else:
            self.dump(
                (self.state.hessian, self.pos0, self.forces0, self.maxstep)
            )

    def gradient_converged(self, gradient):
        e = self.optimizable.get_value()
        if self.nsteps == 0:
            self.counter = 0
            self.last_e = e
        else:
            if abs(self.last_e - e) < 0.0001:
                self.counter += 1
                if self.counter > 2:
                    return True
            else:
                self.counter = 0
                self.last_e = e
        return False

## If you want to use remove_translations as a member function of Atoms.
# Atoms.remove_translations = remove_translations
