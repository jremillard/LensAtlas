# Optiland 0.7.1: why values miss

19 of 117 values miss: 4 because of the package, 15 because of the source or for an unknown reason
that is not Optiland's. Every miss was calculated a second time, with RayOptics or with a separate
ray tracer written for the purpose. The numbers in the models were compared with the `lens.md` and
the source text by a script. All of it was done by the same AI assistant, so a second opinion is
still missing.

## Package

| lens | id | cause |
|---|---|---|
| US9678314B2/embodiment-1 | `ih`, `dist10` | At 40.25 degrees the ray is lost and the result is not a number. Optiland puts it on the wrong crossing of an aspheric surface. RayOptics gives 2.8978 and 1.57, both correct. Still so in Optiland's main branch at 3758e82. A proposed fix gives the same values as RayOptics. |
| US5235464A/comparison-2 | `f`, `ih` | The last step through a gradient lens is a straight line, which makes the rays bend too little. The error depends on the step size: `f` is 50.411 with the default of 0.1 mm, 50.035 with 0.01 and 49.999 with 0.001. A separate integration gives 49.999. Fixed in Optiland's main branch at 3758e82, which gives 49.999 with the default step. |

## Source

| lens | id | cause |
|---|---|---|
| US4286844A/table-1 | `petzval` | Three-digit radii. The rounding moves this value by about 1.2 either way. RayOptics gives the same 187.12. |
| US4286844A/table-1 | `astig45` | The eye relief is only given as "approximately 1.4F", and the value depends strongly on it. RayOptics gives the same 4.31. |
| US4342503A/table-1 | `image` | The printed back focus is too long by the thickness of the front element. RayOptics agrees. |
| US4342503A/table-1 | `d80_axis` | The patent does not say for which image plane or wavelength weights its 24 arc seconds hold. The best plane gives 19.4, and 0.001 units beside it the spot is 3 to 5 larger. RayOptics gives 19.5. |
| US5880879A/table-1 | `focus3` | Misses by 0.002 mm. The patent does not give the indices, so published ones are used. RayOptics gives the same value. |
| US8810903B2/example-1 | `rms` | The tilts are printed to 0.001 degrees, which is too coarse. Turning mirror 6 by 0.00035 degrees brings 0.65 down to 0.026 waves. A separate ray tracer agrees. |
| US8810903B2/example-1 | `max1`, `max3` | The patent does not say which rays or object points it means. `max1` misses by 0.004 degrees. A separate ray tracer gives the same values. |

## Unknown

| lens | id | cause |
|---|---|---|
| 10.3390_mi15010064/table-1 | `inc5` to `inc32`, `nay32` | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
