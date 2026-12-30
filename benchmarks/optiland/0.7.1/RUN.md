# Optiland 0.7.1

[github.com/optiland/optiland](https://github.com/optiland/optiland), version 0.7.1 from PyPI, run
with Python 3.13 on Linux from 2026-12-29 to 30.

```
python -m venv optiland-0.7.1
optiland-0.7.1/bin/pip install optiland==0.7.1
optiland-0.7.1/bin/python benchmarks/run.py optiland 0.7.1
```

It takes about ten minutes on four processor cores.

The models of the core set were written by hand by Claude (Anthropic) from the `lens.md` files, the
others by a program, see [INSTRUCTIONS.md](../../INSTRUCTIONS.md).

## Notes on the models

The faults of the package are described in [SUMMARY.md](SUMMARY.md).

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
- `paraxial.magnification()` has the wrong sign after an odd number of mirrors. The models take it as it is.
- `paraxial.f2()` counts along the axis, so it is negative for a lens that focuses backward after a mirror. The models
  with an odd number of mirrors calculate 1 / power instead.
- The Seidel sums ignore the r^4 term of an `odd_asphere`. The models don't use them.
- Robust ray aiming can end at another ray through the center of the stop, or at none. `causes.csv` names
  the lenses.
