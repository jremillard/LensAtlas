# Lithography lens with four mirrors on one axis for 157 nm, 10 times smaller, NA 0.6

- lens: US6995918B2/example-21
- source: US6995918B2
- example: Example 21, Table 21, FIG. 28, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.1
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 9 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50.487 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.06.
- Field: image heights up to 13.65.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 248.654 | 45.879 | CaF2 |  |
| 2 | sphere | 2498.279 | 433.45 | air |  |
| 3 | even asphere | -430.357 | 17.451 | CaF2 |  |
| 4 | sphere | 1258.317 | 2.793 | air |  |
| 5 | even asphere | -320.814 | -2.793 | mirror | concave mirror |
| 6 | sphere | 1258.317 | -17.451 | CaF2 |  |
| 7 | even asphere | -430.357 | -170.466 | air |  |
| 8 | even asphere | -566426.061 | 200.71 | mirror | convex mirror |
| 9 | even asphere | -1563.039 | 37.005 | CaF2 |  |
| 10 | sphere | -250.953 | 361.172 | air |  |
| 11 | even asphere | -765.976 | -329.94 | mirror | concave mirror |
| 12 | even asphere | 244.884 | -15 | CaF2 |  |
| 13 | sphere | 549.49 | -6.231 | air |  |
| 14 | even asphere | -701.208 | 6.201 | mirror | convex mirror |
| 15 | sphere | 549.49 | 15 | CaF2 |  |
| 16 | even asphere | 244.884 | 283.488 | air |  |
| 17 | sphere | infinity | 46.6 | air | stop |
| 18 | sphere | 244.341 | 23.507 | CaF2 |  |
| 19 | sphere | 57346.724 | 0.1 | air |  |
| 20 | even asphere | 138.156 | 28.77 | CaF2 |  |
| 21 | sphere | 561.247 | 3.336 | air |  |
| 22 | even asphere | 145.732 | 37.036 | CaF2 |  |
| 23 | sphere | 260.318 | 4.99 | air |  |
| 24 | sphere | 111.587 | 15 | CaF2 |  |
| 25 | even asphere | 70.79 | 33.292 | air |  |
| 26 | even asphere | 75.408 | 49.617 | CaF2 |  |
| 27 | sphere | 5689.128 | 36 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.521478E-09 | -8.451485E-14 | 5.214505E-19 | -2.685571E-23 |
| 3 | 0 | -3.993741E-08 | 2.04428E-12 | 1.954603E-14 | 4.016803E-18 |
| 5 | 4.706536 | -4.082512E-08 | -1.158264E-11 | 7.155566E-15 | -2.269483E-19 |
| 7 | 0 | -3.993741E-08 | 2.04428E-12 | 1.954603E-14 | 4.016803E-18 |
| 8 | 5 | -3.971095E-09 | -7.223454E-14 | -1.084017E-18 | 6.587792E-24 |
| 9 | 0 | -4.759165E-09 | 1.313843E-14 | 1.109392E-19 | -1.230866E-24 |
| 11 | 0.3289899 | -3.56808E-10 | -1.380316E-15 | 1.016681E-20 | -6.587533E-26 |
| 12 | 0 | -2.613402E-08 | -9.19871E-13 | -1.784868E-16 | 2.018156E-20 |
| 14 | -4 | -3.882997E-08 | -1.433855E-12 | -1.916913E-16 | 4.859577E-22 |
| 16 | 0 | -2.613402E-08 | -9.19871E-13 | -1.784868E-16 | 2.018156E-20 |
| 20 | 0 | -4.145601E-08 | -2.245516E-12 | -8.58523E-17 | -7.21615E-21 |
| 22 | 0 | 1.029827E-08 | -4.48249E-15 | 1.152103E-17 | 1.349052E-20 |
| 25 | 0 | 1.056111E-07 | 8.819533E-12 | 3.490901E-16 | 2.003722E-20 |
| 26 | 0 | -3.282437E-08 | 3.472717E-12 | -3.391125E-16 | -1.465019E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.1 |  | 0.0004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 36 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 9.56 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
