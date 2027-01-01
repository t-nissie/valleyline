# Example plot of valley lines with MACE MLIP
This `examples/` directory contains some scripts for plotting valley lines for BaTiO<sub>3</sub> using the MACE-MP-0 MLIP.
You need
[GNUPLOT](https://sourceforge.net/projects/gnuplot/) and
[epstopdf](https://tug.org/epstopdf/epstopdf.html) commands.

    git clone https://github.com/t-nissie/valleyline.git
    cd valleyline/examples
    make clean
    uv run --with ase --with 'torch<=2.13' --with 'torch-dftd>=0.5.3' --with 'mace-torch>=0.3.17' make

You will get `plotvalley.eps` and `plotvalley.pdf` like Figure below.

<figure>
  <img src="https://github.com/t-nissie/valleyline/raw/refs/heads/main/examples/plotvalley.jpg" alt="plot of valleylines">
  <figcaption>
    <strong>Figure</strong>
    Example plot of valley lines for BaTiO<sub>3</sub> using the MACE-MP-0 MLIP
    2023-12-03-mace-128-L1_epoch-199.model.
  </figcaption>
</figure>
