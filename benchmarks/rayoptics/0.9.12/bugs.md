Every fault was checked with a second, separate calculation.

1. **A ray takes a later crossing of a steep asphere instead of the first one**, or none. It is then lost, or it
   lands at a wrong height without a warning. In a comparison of 78,115 rays in the 13,148 lenses that were here on
   2026-12-28, 1,993 rays in 1,350 lenses were wrong, 458 of them without an error. Example: the chief ray of
   [US10353170B2, embodiment 2](US/10353/US10353170B2/embodiment-2.py), where a separate ray trace gives the
   printed height. Reported: [ray-optics #241](https://github.com/mjhoptics/ray-optics/issues/241).
2. **A grating on a curved surface has its lines spaced along the surface instead of along the chord.** The
   spectrometers with curved gratings miss Zemax by 0.5 %. Reported:
   [ray-optics #242](https://github.com/mjhoptics/ray-optics/issues/242).
3. **The distance of the entrance pupil is too small by the cube of the index when the object is in glass.**
   Example: [US7023622B2, table 7](US/7023/US7023622B2/table-7.py). Reported:
   [ray-optics #243](https://github.com/mjhoptics/ray-optics/issues/243).
4. **A grating fails for some rays at normal incidence.** Reported:
   [ray-optics #244](https://github.com/mjhoptics/ray-optics/issues/244).
5. **The focal length and all other paraxial values leave out the r^2 term of aspheres.** Real rays use it.
   This is the cause of about 370 missed values. Example:
   [US10473902B2, example 1](US/10473/US10473902B2/example-1.py) gives a focal length of 8.631 mm. The patent
   prints 8.05 mm, and a separate calculation gives 8.050 mm. Reported:
   [ray-optics #245](https://github.com/mjhoptics/ray-optics/issues/245).
6. **`RadialPolynomial` adds nothing to the third-order aberrations**, neither its conic constant nor its r^4
   term. Reported: [ray-optics #246](https://github.com/mjhoptics/ray-optics/issues/246).
7. **A glass made from index and Abbe number has the wrong dispersion.** An Abbe number of 81.6 becomes 91.5. The
   cause is a wrong sign in the package opticalglass 2.0.3. Example:
   [Yang2016a](../../../designs/collections/LensLibrary/Yang2016a/lens.md). Reported:
   [opticalglass #21](https://github.com/mjhoptics/opticalglass/issues/21).
8. **`aim_chief_ray` can fail without an error.** The ray then misses the center of the stop. The setting
   `is_wide_angle=True` helps in most lenses, also below 60 degrees half field, but not in all: 44 lenses still
   failed on 2026-12-28. Example: [US10007087B2, embodiment 2](US/10007/US10007087B2/embodiment-2.py). Not
   reported.
