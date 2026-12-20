from collections.abc import Sequence
import numpy as np
from ase import Atoms

perovskite_scaled_centrosymmetrics = np.array([
    [0.0, 0.0, 0.0],  # Ba
    [0.5, 0.5, 0.5],  # Ti
    [0.0, 0.5, 0.5],  # O1
    [0.5, 0.0, 0.5],  # O2
    [0.5, 0.5, 0.0],  # O3
])


def perovskite_with_displacements(
    A: str = "Ba",
    B: str = "Ti",
    O: str = "O",
    lattice_constant: float = 4.01,
    symmetry: Sequence[int] = (1, 0, 0),  # (1,0,0) tetragonal, (1,1,0) orthorhombic, (1,1,1) rhombohedral
    displacement_amplitude: float = 0.07,
) -> Atoms:
    """Create a 5-atom ABO3 perovskite cell with symmetry-constrained displacements."""
    scaled_positions = perovskite_scaled_centrosymmetrics.copy()
    cell = [lattice_constant, lattice_constant, lattice_constant]
    amp = displacement_amplitude / np.linalg.norm(symmetry)
    for index, value in enumerate(symmetry):
        scaled_positions[0][index] += amp * value
        scaled_positions[1][index] += amp * value
        cell[index] += amp * value
    return Atoms(
        symbols=[A, B, O, O, O],
        scaled_positions=scaled_positions,
        cell=cell,
        pbc=True,
    )
