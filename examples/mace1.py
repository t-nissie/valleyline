#!/usr/bin/env python3
# Usage: cd ..; uv run --with ase --with 'torch<=2.13' --with 'torch-dftd>=0.5.3' --with 'mace-torch>=0.3.17' python examples/mace1.py
##
import numpy as np
from ase.optimize.bfgs import BFGS
from ase.filters import FrechetCellFilter
from mace.calculators import mace_mp
from valleyline import (
    perovskite_scaled_centrosymmetrics,
    perovskite_with_displacements,
    remove_translations,
    valleyLineBFGS,
)

symmetry=(1,0,0)
steps = 100
amp=0.045

atoms = perovskite_with_displacements(symmetry=symmetry, displacement_amplitude=amp)
atoms.calc = mace_mp(model="medium", dispersion=True)

# valley line optimization
if amp==0.000:
    optimizer =           BFGS(FrechetCellFilter(atoms))
    optimizer.run(fmax=0.02,steps=steps)
    displacements = np.array([[0,0,0], [0,0,0], [0,0,0], [0,0,0], [0,0,0]])
else:
    optimizer = valleyLineBFGS(FrechetCellFilter(atoms), perovskite_scaled_centrosymmetrics, symmetry)
    optimizer.run(fmax=0.02, steps=steps)
    displacements = remove_translations(atoms, perovskite_scaled_centrosymmetrics, symmetry)

# Report the result
norms = np.sqrt(np.sum(displacements**2, axis=0))
a, b, c, alpha, beta, gamma = atoms.cell.cellpar(radians=True)
v = norms * [a, b, c]
v=norms*[a,b,c]
u=np.sqrt( v[0]**2 + v[1]**2 + v[2]**2 + 2*(  v[1]*v[2]*np.cos(alpha)
                                            + v[2]*v[0]*np.cos(beta )
                                            + v[0]*v[1]*np.cos(gamma)) )
eta_x = displacements[:, 0] / np.linalg.norm(displacements[:, 0])
print(gamma)
# valley: u E eta_A_x eta_B_x eta_O_I_x eta_O_II_x eta_O_III_x a b c alpha beta gamma
print("valley:", u, atoms.get_potential_energy(), *eta_x, *atoms.cell.cellpar())
#Local variables:
#  compile-command: "cd ..; uv run --with ase --with 'torch<=2.13' --with 'torch-dftd>=0.5.3' --with 'mace-torch>=0.3.17' python examples/mace1.py"
#End:
