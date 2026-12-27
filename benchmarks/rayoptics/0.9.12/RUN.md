# RayOptics 0.9.12

[github.com/mjhoptics/ray-optics](https://github.com/mjhoptics/ray-optics), version 0.9.12 from PyPI,
run with Python 3.13 on Linux on 2026-12-27.

```
python -m venv rayoptics-0.9.12
rayoptics-0.9.12/bin/pip install rayoptics==0.9.12
rayoptics-0.9.12/bin/python benchmarks/run.py rayoptics 0.9.12
```

It takes a few minutes. On a Linux machine without a desktop, the import needs the system
libraries `libegl1` and `libgl1`.

The models were written by Claude (Anthropic) from the `lens.md` files.

## Notes on the models

- Glasses given as index and Abbe number use the package's own glass model at the d line. The
  anamorphic lens is given at the e line and uses constant indices.
- `rayoptics.environment` is used with an object distance of 1e10 for an object at infinity. Models
  that trace many single rays start them on a plane close to the lens, to keep all digits.
- Diffractive surface: `DiffractiveElement` with `radial_phase_fct`. Its coefficients are path
  lengths, as in the patent.
- Not supported: gradient index and XY polynomial surfaces.
- `ThinLens` is a holographic element for one pair of points, not an ideal lens.
- `fod.enp_dist` is wrong when the object is in glass.
- Gratings fail at exactly normal incidence, so those rays start 0.0001 mm off the axis.
- Steep aspheres: the search for the crossing of ray and surface can end at a wrong crossing.
  `causes.csv` names the lenses.
