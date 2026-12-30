# Lithography lens with four mirrors on one axis for 157 nm, 8 times smaller, NA 0.6

- lens: US6995918B2/example-20
- source: US6995918B2
- example: Example 20, Table 20, FIG. 27, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.125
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

- Object at a distance of 50 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.075.
- Field: image heights up to 13.65.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 245.198 | 40.746 | CaF2 |  |
| 2 | sphere | 565.312 | 378.944 | air |  |
| 3 | even asphere | -198.743 | 15 | CaF2 |  |
| 4 | sphere | -553.813 | 2.806 | air |  |
| 5 | even asphere | -383.608 | -2.806 | mirror | concave mirror |
| 6 | sphere | -553.813 | -15 | CaF2 |  |
| 7 | even asphere | -198.743 | -358.732 | air |  |
| 8 | even asphere | 6976.362 | 386.889 | mirror | concave mirror |
| 9 | even asphere | 355.685 | 51.49 | CaF2 |  |
| 10 | sphere | -12321.788 | 369.283 | air |  |
| 11 | even asphere | -1028.093 | -343.512 | mirror | concave mirror |
| 12 | even asphere | 730.908 | -15 | CaF2 |  |
| 13 | sphere | -1511.63 | -0.1 | air |  |
| 14 | even asphere | -1023.03 | 0.07 | mirror | convex mirror |
| 15 | sphere | -1511.63 | 15 | CaF2 |  |
| 16 | even asphere | 730.908 | 323.513 | air |  |
| 17 | sphere | infinity | 39.007 | air | stop |
| 18 | sphere | 302.719 | 22.983 | CaF2 |  |
| 19 | sphere | -6847.78 | 21.36 | air |  |
| 20 | even asphere | 145.723 | 31.514 | CaF2 |  |
| 21 | sphere | 618.67 | 8.713 | air |  |
| 22 | even asphere | 147.653 | 25.174 | CaF2 |  |
| 23 | sphere | 391.95 | 8.285 | air |  |
| 24 | sphere | 121.433 | 15 | CaF2 |  |
| 25 | even asphere | 80.944 | 14.809 | air |  |
| 26 | even asphere | 94.829 | 68.564 | CaF2 |  |
| 27 | sphere | -806.611 | 36 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.707002E-08 | -8.717359E-13 | 1.291774E-17 | -8.046083E-23 |
| 3 | 0 | -1.285216E-08 | -4.644289E-12 | -1.098284E-15 | 4.074896E-20 |
| 5 | 1.853481 | -5.942386E-09 | -1.921556E-12 | -3.991601E-16 | 3.066166E-20 |
| 7 | 0 | -1.285216E-08 | -4.644289E-12 | -1.098284E-15 | 4.074896E-20 |
| 8 | 4.692105 | 6.776075E-09 | -1.213133E-13 | 2.083765E-18 | -3.379785E-23 |
| 9 | 0 | -7.268271E-09 | 3.352308E-15 | -1.357278E-19 | -1.824547E-24 |
| 11 | 1.213373 | -1.515625E-10 | -6.598956E-15 | 2.230167E-19 | -3.018642E-24 |
| 12 | 0 | 2.663004E-09 | -5.964634E-12 | -3.132031E-15 | 3.139422E-19 |
| 14 | 3.81812 | -5.33936E-08 | -6.525763E-12 | -2.026068E-15 | 1.112273E-19 |
| 16 | 0 | 2.663004E-09 | -5.964634E-12 | -3.132031E-15 | 3.139422E-19 |
| 20 | 0 | -4.537132E-08 | -1.444034E-12 | -6.237537E-17 | -1.225622E-20 |
| 22 | 0 | 2.25881E-08 | -2.784423E-12 | -4.694218E-17 | 4.207858E-20 |
| 25 | 0 | 1.0332E-07 | -6.071918E-12 | -2.759843E-15 | -3.195258E-19 |
| 26 | 0 | -2.135939E-08 | -6.495251E-12 | -2.642392E-15 | -2.96334E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.125 |  | 0.0005 | printed | text |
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
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
