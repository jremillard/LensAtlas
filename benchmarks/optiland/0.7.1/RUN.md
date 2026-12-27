# Optiland 0.7.1

[github.com/optiland/optiland](https://github.com/optiland/optiland), version 0.7.1 from PyPI, run
with Python 3.13 on Linux on 2026-12-27.

```
python -m venv optiland-0.7.1
optiland-0.7.1/bin/pip install optiland==0.7.1
optiland-0.7.1/bin/python benchmarks/run.py optiland 0.7.1
```

It takes about 10 seconds.

The models were written by Claude (Anthropic) from the `lens.md` files.

## Notes on the models

- Glasses given as index and Abbe number use `AbbeMaterial(..., model="buchdahl")`, or
  `AbbeMaterialE` for the e line.
- Gradient index: one model for each wavelength, because the material has no dispersion. The default
  step of 0.1 mm is used.
- Freeform mirrors: Optiland cannot aim rays through them, so the model sets up the rays.
- Cylinders in XZ: the paraxial functions only cover YZ, so real rays close to the axis are used.
