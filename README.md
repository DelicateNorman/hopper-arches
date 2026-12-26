# How wide can a frictionless clog be?

[16-page note](proof.pdf) · [Source](proof.md) · [Figure](arches.pdf) · [Selected technical checks](trace.jsonl)

For unit hard disks in a smooth right-angle hopper, can a strict local minimum of gravitational potential have arbitrarily large clearance? The width is measured between the **center constraints**, at the height of the lowest center. See §§2–3 for the question and partial results. The model does not count disk rotations or impose a floor.

![Strict collective minimum versus an unsupported chain](arches.png)

Both examples are in force balance and stable against moving any disk by itself. Only the left one passes the full stability test. The two panels are drawn at separate scales. Solid lines show physical walls cut below the assembly; dashed lines show the center constraints. The cut height in the illustration does not define the width.

## Verification

Use Python 3.12 with assertions enabled. Tested with:

```sh
python -m pip install sympy==1.14.0 numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
python certificate.py
python compare.py
```

- [certificate.py](certificate.py) needs only SymPy. It builds contact inequalities from the coordinates in §5. Expect 14 rows, determinant −9/16, minimum reaction $2-\sqrt3$, and minimum squared-distance slack 1 among noncontacts. It checks each individual constraint deletion and rejects four altered inputs. It is specific to the square certificate; a general solution may have redundant contacts.
- [compare.py](compare.py) reconstructs the example directly in horizontal and vertical coordinates. It tests the velocity cone by linear programming, checks equilibrium separately and rebuilds the figure. Expect collective strictness only for the seven-disk case and individual strictness in all four tests. The physical weights are 1, so the §5 reactions are divided by $\sqrt2$. These floating point calculations are diagnostics.

For general constructions §4 supplies the test: full column rank and a strictly positive force solution. An arbitrarily wide family would also need a proof of nonoverlap, wall feasibility and diverging width for all sizes used. The analytic support count in §§7–14 does not use numerical enumeration.

Build with Pandoc and TeX Live including newtx and sourcesanspro:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers. Text and data: CC BY 4.0. Code: Apache-2.0. The trace contains selected dated checks, not a complete transcript.
