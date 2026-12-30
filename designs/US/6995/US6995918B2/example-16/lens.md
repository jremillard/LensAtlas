# Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-16
- source: US6995918B2
- example: Example 16, Table 16, FIG. 23, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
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

- Object at a distance of 50.267 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.12.
- Field: image heights up to 13.65.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 282.936 | 21.255 | CaF2 |  |
| 2 | sphere | 3684.211 | 449.103 | air |  |
| 3 | even asphere | -267.457 | 15 | CaF2 |  |
| 4 | sphere | -1371.221 | 5.446 | air |  |
| 5 | even asphere | -321.384 | -5.446 | mirror | concave mirror |
| 6 | sphere | -1371.221 | -15 | CaF2 |  |
| 7 | even asphere | -267.457 | -338.525 | air |  |
| 8 | even asphere | -1540.132 | 368.971 | mirror | convex mirror |
| 9 | even asphere | 440.699 | 35.89 | CaF2 |  |
| 10 | sphere | -1887.67 | 362.966 | air |  |
| 11 | even asphere | -922.802 | -332.666 | mirror | concave mirror |
| 12 | even asphere | 8422.125 | -15 | CaF2 |  |
| 13 | sphere | -462.452 | -5.3 | air |  |
| 14 | even asphere | -1026.228 | 5.27 | mirror | convex mirror |
| 15 | sphere | -462.452 | 15 | CaF2 |  |
| 16 | even asphere | 8422.125 | 268.193 | air |  |
| 17 | sphere | infinity | 64.503 | air | stop |
| 18 | sphere | 237.89 | 23.809 | CaF2 |  |
| 19 | sphere | 2990.697 | 12.038 | air |  |
| 20 | even asphere | 135.928 | 34.579 | CaF2 |  |
| 21 | sphere | 622.051 | 3.846 | air |  |
| 22 | even asphere | 144.391 | 38.185 | CaF2 |  |
| 23 | sphere | 205.17 | 2.454 | air |  |
| 24 | sphere | 114.728 | 15 | CaF2 |  |
| 25 | even asphere | 72.687 | 9.881 | air |  |
| 26 | even asphere | 78.971 | 64.113 | CaF2 |  |
| 27 | sphere | 2179.982 | 36 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.950479E-08 | -1.556107E-12 | 1.719144E-17 | 2.105431E-21 |
| 3 | 0 | -5.113917E-09 | -2.873876E-12 | 2.602766E-17 | 6.788996E-20 |
| 5 | 0.7999895 | -1.716298E-09 | -1.163867E-12 | 2.214635E-18 | 2.170496E-20 |
| 7 | 0 | -5.113917E-09 | -2.873876E-12 | 2.602766E-17 | 6.788996E-20 |
| 8 | 5 | 3.994191E-09 | -6.866541E-14 | -1.799842E-18 | -3.213142E-23 |
| 9 | 0 | -4.745677E-09 | 9.727308E-15 | -1.32301E-19 | 1.552321E-24 |
| 11 | -0.3742879 | -9.987061E-11 | -8.267759E-16 | 2.319422E-20 | -3.735582E-26 |
| 12 | 0 | 1.25624E-08 | 2.224328E-12 | -1.743188E-15 | 1.674418E-19 |
| 14 | 3.92273 | -2.955486E-08 | -3.015675E-13 | -1.303534E-15 | 8.709164E-20 |
| 16 | 0 | 1.25624E-08 | 2.224328E-12 | -1.743188E-15 | 1.674418E-19 |
| 20 | 0 | -4.228533E-08 | -1.756337E-12 | -1.341137E-16 | -8.21653E-21 |
| 22 | 0 | 1.397442E-08 | -6.652675E-13 | 1.180182E-16 | 1.951605E-20 |
| 25 | 0 | 4.243718E-08 | 1.00814E-11 | -5.060486E-16 | -5.298502E-20 |
| 26 | 0 | -1.15271E-07 | 4.63312E-12 | -7.18429E-16 | -1.928268E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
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
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
