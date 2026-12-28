# Optiland 0.7.1

[github.com/optiland/optiland](https://github.com/optiland/optiland), version 0.7.1 from PyPI, run
with Python 3.13 on Linux on 2026-12-28.

```
python -m venv optiland-0.7.1
optiland-0.7.1/bin/pip install optiland==0.7.1
optiland-0.7.1/bin/python benchmarks/run.py optiland 0.7.1
```

It takes a few minutes.

The models of the core set were written by hand by Claude (Anthropic) from the `lens.md` files, the
others by a program, see [INSTRUCTIONS.md](../../INSTRUCTIONS.md).

## Notes on the models

- Glasses given as index and Abbe number use `AbbeMaterial(..., model="buchdahl")`, or
  `AbbeMaterialE` for the e line.
- Gradient index: one model for each wavelength, because the material has no dispersion. The default
  step of 0.1 mm is used.
- Freeform mirrors: Optiland cannot aim rays through them, so the model sets up the rays.
- Cylinders in XZ: the paraxial functions only cover YZ, so real rays close to the axis are used.
- Steep aspheres: the search for the crossing of ray and surface can end at a wrong crossing. The
  chief ray is then lost, or lands at a wrong height without a warning. The models do nothing against
  it, and `causes.csv` names the lenses.
- The crossing is found to 1e-6 mm by default. That is too coarse at 13 nm, so the EUV model of
  US 6,033,079 sets `tol=1e-12`.
- The Seidel sums ignore the r^4 term of an `odd_asphere`. The models don't use them.
- Robust ray aiming can end at another ray through the center of the stop, or at none. `causes.csv` names
  the lenses.
