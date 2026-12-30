Every fault was checked with a second, separate calculation. None of them has been reported to the authors.

1. **A ray takes the wrong crossing of a steep asphere.** The search for the crossing of ray and surface starts
   at the conic without its aspheric terms and can end at a later crossing, or at none. The ray is then lost, or
   it lands at a wrong height without a warning. In a comparison of 78,115 rays in the 13,148 lenses that were here
   on 2026-12-28, 5,535 rays in 3,160 lenses were wrong. In 4,752 of them the right crossing is the first one that the
   ray meets, so there is no doubt. Example: the chief ray of
   [US10162155B2, embodiment 2](US/10162/US10162155B2/embodiment-2.py) lands at 4.565 mm. The patent prints
   4 mm, and a separate ray trace gives 3.997 mm.
2. **The magnification has the wrong sign after an odd number of mirrors.** `paraxial.magnification()` divides by the
   index behind the last surface, but does not count that the light runs backward there. A single concave mirror
   with the object at its center of curvature gives +1 instead of -1, while the real ray of the same model lands
   at -1. Example: [US6995833B2, embodiment 1](US/6995/US6995833B2/embodiment-1.py), a lithography lens
   with one mirror, gives +0.25 instead of the printed -0.25.
3. **The third-order (Seidel) sums leave out the r^4 term of an `odd_asphere`.** An `even_asphere` with the same
   shape gives the right sums. No model here uses them, so no value below shows it. Any lens with odd terms has
   it, for example [US10473902B2, example 1](US/10473/US10473902B2/example-1.py).
4. **Robust ray aiming can fail without a warning.** In 16 lenses it finds no ray through the center of the stop
   although there is one, for example [US10698183B2, table 16](US/10698/US10698183B2/table-16.py). In about
   30 values it ends at a second ray that also passes the center of the stop. Those are counted as `unknown`.
5. **Robust ray aiming can depend on what was traced before.** The same field gives another result after another
   order of calls. Example:
   [Yang2016a](../../../designs/collections/LensLibrary/Yang2016a/lens.md).
6. **The default accuracy of the crossing is too coarse for very short wavelengths.** The search stops at
   1e-6 mm. That is a large part of a wavelength at 13 nm. The model of US6033079 sets `tol=1e-12`.
7. **Gradient glass: the last step through the lens is a straight line,** so the rays bend too little, and the
   error depends on the step. Example: [US5235464A, comparison 2](US/5235/US5235464A/comparison-2.py). The main
   branch of Optiland had this fixed at commit 3758e82, after version 0.7.1.
