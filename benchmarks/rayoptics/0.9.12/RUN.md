# RayOptics 0.9.12

[github.com/mjhoptics/ray-optics](https://github.com/mjhoptics/ray-optics), version 0.9.12 from PyPI,
run with Python 3.13 on Linux from 2026-12-29 to 30.

```
python -m venv rayoptics-0.9.12
rayoptics-0.9.12/bin/pip install rayoptics==0.9.12
rayoptics-0.9.12/bin/python benchmarks/run.py rayoptics 0.9.12
```

It takes about ten minutes on four processor cores. On a Linux machine without a desktop, the import needs the system
libraries `libegl1` and `libgl1`.

The models of the core set were written by hand by Claude (Anthropic) from the `lens.md` files, the
others by a program, see [INSTRUCTIONS.md](../../INSTRUCTIONS.md).

## Notes on the models

The faults of the package are described in [SUMMARY.md](SUMMARY.md).

- Glasses given as index and Abbe number use the package's own glass model at the d line. The
  anamorphic lens is given at the e line and uses constant indices.
- These glasses have the right index at the d line but the wrong dispersion: an Abbe number of 64.17
  becomes 68.04. The cause is a wrong sign in `Buchdahl2.update` of the package opticalglass 2.0.3,
  which RayOptics uses. It matters only for models that use such a glass at another wavelength. A
  trial with the sign corrected changed 68 values in 21 lenses. Only the lateral color of
  `collections/LensLibrary/Yang2016a` went from miss to match, and no match was lost. The results here
  are those of the package as released.
- `rayoptics.environment` is used with an object distance of 1e10 for an object at infinity. Models
  that trace many single rays start them on a plane close to the lens, to keep all digits.
- Diffractive surface: `DiffractiveElement` with `radial_phase_fct`. Its coefficients are path
  lengths, as in the patent.
- Not supported: gradient index and XY polynomial surfaces.
- `ThinLens` is a holographic element for one pair of points, not an ideal lens. Lenses that need an
  ideal lens are not supported.
- `fod.enp_dist` is too small by the cube of the index when the object is in glass.
- A grating on a curved surface has its lines equally spaced along the surface instead of along the
  chord. The two spectrometers with spherical and toroidal gratings miss Zemax by 0.5% for that
  reason, which is within the tolerance.
- Gratings fail at exactly normal incidence, so those rays start 0.0001 mm off the axis.
- Steep aspheres: the search for the crossing of ray and surface can end at a wrong crossing.
  `causes.csv` names the lenses.
- The r^2 term of an asphere counts for real rays, but not for the focal length and other paraxial values.
- `RadialPolynomial` adds nothing to the third-order aberrations.
- `aim_chief_ray` can fail without an error. The models check that the ray meets the center of the
  stop. Where it does not, they use `is_wide_angle=True`, also for lenses below 60 degrees half field.
- The image of some lenses lies in glass. There `fod.efl` is the focal length times the index, so the
  models divide by it.
