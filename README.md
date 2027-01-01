# valleyline for ferroelectric perovskite oxides like BaTiO3

**valleyline** traces valley bottom lines on the potential energy surface (PES) around the centrosymmetric cubic perovskite structure,
e.g. ferroelectric BaTiO<sub>3</sub>, using the Atomic Simulation Environment (ASE) Python library.

* GitHub: https://github.com/t-nissie/valleyline
* PyPI: https://pypi.org/project/valleyline/
* DeepWiki: https://deepwiki.com/t-nissie/valleyline


## Introduction
While machine-learning interatomic potentials (MLIPs) are gaining popularity,
it is not immediately clear whether they are suitable for ferroelectric oxides like BaTiO<sub>3</sub>.
Ideally, one would evaluate an MLIP by performing heating-up and cooling-down molecular dynamics (MD) simulations of
BaTiO<sub>3</sub> to determine its three phase-transition temperatures and
temperature dependence of its lattice constants.
However, such MD simulations with a large supercell (8 x 8 x 8 unit cells with 2,560 atoms, for example)
are highly time-consuming, even when accelerated by GPUs.
In this work, we implement the
"valley line method"[1,2]
using the Atomic Simulation Environment (ASE) Python library[3].
As illustrated by the thick solid lines in Fig.1(a), a valley line is defined as the
minimum-energy path (valley bottom) on the potential energy surface (PES) connecting the
centrosymmetric cubic saddle point to the ferroelectric energy minima as the
amplitude of atomic displacements and crystal deformation increases.
Around the cubic structure, the valley line initially follows the eigenvector direction of
the unstable Γ<sub>15</sub> soft mode (dashed line) at small displacements,
and subsequently curves toward the global minima at larger displacements and non-zero strains.
If the crystal is slightly elongated,
the minima may get deeper and far from the origin as illustrated in Fig.1(c,d).
This implementation automatically traces and visualizes these valley lines along
the distinct directions ([001], [110], and [111])) of polar distortions in ferroelectric perovskite oxides,
enabling a quick preliminary assessment of an MLIP's applicability.

<figure>
  <img src="https://github.com/t-nissie/valleyline/raw/refs/heads/main/figures/perovskite-contours.jpg" alt="Figure of perovskite structures and contours">
  <figcaption>
    <strong>Figure 1.</strong> Potential energy surfaces (PES) for zone-center distortions of a
    ferroelectric 𝐴𝐵O<sub>3</sub> perovskite on a two-dimensional subspace
    (𝑣<sub>𝑧</sub><sup>𝐴</sup>, 𝑣<sub>𝑧</sub><sup>𝐵</sup>) of atomic-displacement space of
    (𝑣<sub>𝑧</sub><sup>𝐴</sup>, 𝑣<sub>𝑧</sub><sup>𝐵</sup>,
    𝑣<sub>𝑧</sub><sup>O<sub>I</sub></sup>,
    𝑣<sub>𝑧</sub><sup>O<sub>II</sub></sup>,
    𝑣<sub>𝑧</sub><sup>O<sub>III</sub></sup>).
    (a) Schematic contour plot for atomic displacements from the
    centrosymmetric cubic structure (b), strain 𝑒<sub>𝑧𝑧</sub>=0, is compared to
    (c) that from the tetragonal structure (d), 𝑒<sub>𝑧𝑧</sub> > 0.
    Thick solid lines are the valley lines for fixed 𝑒<sub>𝑧𝑧</sub>=0 or  𝑒<sub>𝑧𝑧</sub> > 0.
    Dashed lines show the direction of the Γ<sub>15</sub> soft-mode eigenvector at zero strain.
    Note that the direction is tangential to the valley line at 𝑣<sub>𝑧</sub><sup>𝜏</sup>=0 for 𝑒<sub>𝑧𝑧</sub>=0,
    but this is not the case for 𝑒<sub>𝑧𝑧</sub>≠0.
  </figcaption>
</figure>

## Installation

    pip install valleyline


## Implementation
As depicted in Fig.1(b), from the centrosymmetric cubic perovskite 𝐴𝐵O<sub>3</sub>,
let us define displacements 𝑣<sub>𝛼</sub><sup>𝜏</sup>
of atoms 𝜏 (=𝐴, 𝐵, O<sub>I</sub>, O<sub>II</sub>, O<sub>III</sub>)
in the Cartesian directions of 𝛼 (=𝑥, 𝑦, 𝑧),
under the sum rule of
𝑣<sub>𝛼</sub><sup>𝐴</sup>+
𝑣<sub>𝛼</sub><sup>𝐵</sup>+
𝑣<sub>𝛼</sub><sup>O<sub>I</sub></sup>+
𝑣<sub>𝛼</sub><sup>O<sub>II</sub></sup>+
𝑣<sub>𝛼</sub><sup>O<sub>III</sub></sup>=0, for any 𝛼.
To trace the valley lines on PES, we perform atomic-structural optimization on a
sphere of constant radius 𝑢=|𝒗| over a range of 𝑢 as illustrated in Fig.2.
**valleyline** inherits the [BFGS class in ASE](https://gitlab.com/ase/ase/-/tree/master/ase/optimize?ref_type=heads).

<img src="https://github.com/t-nissie/valleyline/raw/refs/heads/main/figures/largesphere.jpg" alt="Figure of a sphere and vector" width="300">
  <figcaption>
    <strong>Figure 2.</strong>  Schematic illustration of
    the iterative optimization on a constant-𝑢 sphere from the displacement vector
    𝒗<sub>𝑖</sub> at the 𝑖-th iteration to
    𝒗<sub>𝑖+1</sub> at the (𝑖+1)-th iteration.
    𝒅<sub>BFGS</sub> is the step vector suggested by the original BFGS optimization method.
    Instead, we use 𝒅, obtained by projecting 𝒅<sub>BFGS</sub> onto the
    plane perpendicular to 𝒗<sub>𝑖</sub>, to determine 𝒗<sub>𝑖+1</sub> = 𝒗<sub>𝑖</sub> + 𝒅.
    𝒗<sub>𝑖+1</sub> is then slightly rescaled to fit onto the sphere.
    This scheme is simpler than the Hessian-based scheme described in Ref.1.
  </figcaption>
</figure>


## Usage
See files in [examples/](https://github.com/t-nissie/valleyline/tree/main/examples).

### Applications
* Quick assessment of an MLIP's applicability to ferroelectric perovskite oxides
* Helping parameter determination for [feram MD simulator](https://loto.sourceforge.net/feram/)


## Calculated valley lines with MACE MLIP
Calculated valley lines for BaTiO<sub>3</sub> using the MACE-MP-0 MLIP[4] (2024-01-07-mace-128-L2_epoch-199.model)
without and with D3 van der Waals correction[5,6] as implemented in the
torch-dftd Python package
are plotted in the upper panels of Fig.3.
Normalized displacements for [001] distortion that depends on 𝑢 are also plotted in the bottom panels.
Without the D3 correction, the double wells seem too deep to reproduce
the experimentally observed three structure phase transitions of BaTiO<sub>3</sub>
because the MLIP is trained on PBE-type GGA first-principles calculations[2].
Meanwhile, with the D3 correction, the double wells become shallower,
which may improve the reproduction of the phase transitions of BaTiO<sub>3</sub> using PBE-based MLIPs.

<figure>
  <img src="https://github.com/t-nissie/valleyline/raw/refs/heads/main/figures/four.jpg" alt="four panels of plots" width="800">
  <figcaption>
    <strong>Figure 3.</strong>
    Calculated valley lines for BaTiO<sub>3</sub> using the MACE-MP-0 MLIP[4]
    2024-01-07-mace-128-L2_epoch-199.model
    without (left) and with (right) the D3 van der Waals correction[5,6] (upper panels).
    Normalized atomic displacements for the [001] distortion are also plotted as functions of 𝑢 (bottom panels).
  </figcaption>
</figure>


## Development of valleyline
You can `uv run` one-shot constant-𝑢 optimization
with  [examples/mace1.py](https://github.com/t-nissie/valleyline/blob/main/examples/mace1.py).
See also [pyproject.toml](https://github.com/t-nissie/valleyline/blob/main/pyproject.toml).

    git clone git@github.com:t-nissie/valleyline.git
    cd valleyline
    uv run --with 'torch<=2.13' --with 'torch-dftd>=0.5.3' --with 'mace-torch>=0.3.17' python examples/mace1.py

Build and upload the packages. You may need a token in `~/.pypirc`.

    python3 -m build
    python3 -m twine upload --repository pypi dist/valleyline-0.2.0*


## Copyright and License
Copyright &#169; 2026 Takeshi Nishimatsu

Like ASE, valleyline is released under the
[GNU Lesser General Public License](http://www.gnu.org/licenses/lgpl-3.0.html) (LGPL).


## References
 1. T. Hashimoto, T. Nishimatsu, H. Mizuseki, Y. Kawazoe, A. Sasaki and Y. Ikeda:
    "ab initio Determination of Total-Energy Surfaces for Distortions of Ferroelectric Perovskite Oxides"
    Jpn. J. Appl. Phys. 43 (2004) 6785 https://doi.org/10.1143/JJAP.43.6785 .
 2. T. Nishimatsu, M. Iwamoto, Y. Kawazoe and U. V. Waghmare:
    "First-principles accurate total energy surfaces for polar structural distortions of
    BaTiO<sub>3</sub>, PbTiO<sub>3</sub>, and SrTiO<sub>3</sub>: Consequences for structural transition temperatures"
    Phys. Rev. B 82 (2010) 134106 https://doi.org/10.1103/PhysRevB.82.134106 .
 3. A. Hjorth Larsen et al.:
    "The atomic simulation environment -- a Python library for working with atoms"
    Journal of Physics: Condensed Matter 29 (2017) 273002 https://doi.org/10.1088/1361-648x/aa680e .
 4. X. Liu, K. Zeng, Z. Luo, Y. Wang, T. Zhao and Z. Xu:
    "Fine-tuning universal machine-learned interatomic potentials: A Tutorial on methods and applications"
    Journal of Applied Physics 139 (2026) 041101 https://doi.org/10.1063/5.0299305 .
 5. S. Grimme, J. Antony, S. Ehrlich, and H. Krieg:
    "A consistent and accurate ab initio parametrization of
    density functional dispersion correction (DFT-D) for the 94 elements H–Pu"
    J. Chem. Phys. 132, 154104 (2010), https://doi.org/10.1063/1.3382344 .
 6. S. Grimme, S. Ehrlich and L. Goerigk:
    "Effect of the damping function in dispersion corrected density functional theory"
    Journal of Computational Chemistry 32 (2011) 1456 https://doi.org/10.1002/jcc.21759 .
