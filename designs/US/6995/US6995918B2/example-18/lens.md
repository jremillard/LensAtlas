# Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-18
- source: US6995918B2
- example: Example 18, Table 18, FIG. 25, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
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

- Object at a distance of 51.375 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.15.
- Field: image heights up to 20.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 294.105 | 24.41 | CaF2 |  |
| 2 | sphere | -2765.072 | 417.053 | air |  |
| 3 | even asphere | -116.294 | 15 | CaF2 |  |
| 4 | sphere | -2872.831 | 20.722 | air |  |
| 5 | even asphere | -186.216 | -20.722 | mirror | concave mirror |
| 6 | sphere | -2872.831 | -15 | CaF2 |  |
| 7 | even asphere | -116.294 | -383.291 | air |  |
| 8 | even asphere | -1505.962 | 429.623 | mirror | convex mirror |
| 9 | even asphere | 444.041 | 63.934 | CaF2 |  |
| 10 | sphere | -3099.408 | 334.815 | air |  |
| 11 | even asphere | -948.436 | -300.896 | mirror | concave mirror |
| 12 | even asphere | -314.227 | -16.435 | CaF2 |  |
| 13 | sphere | -824.068 | -7.484 | air |  |
| 14 | even asphere | -325.089 | 7.484 | mirror | convex mirror |
| 15 | sphere | -824.068 | 16.435 | CaF2 |  |
| 16 | even asphere | -314.227 | 301.796 | air |  |
| 17 | sphere | infinity | 55.267 | air | stop |
| 18 | sphere | 654.524 | 17.101 | CaF2 |  |
| 19 | even asphere | -493.112 | 0.1 | air |  |
| 20 | even asphere | 127.646 | 36.817 | CaF2 |  |
| 21 | sphere | 9721.169 | 9.587 | air |  |
| 22 | even asphere | 124.513 | 19.292 | CaF2 |  |
| 23 | sphere | 107.027 | 11.036 | air |  |
| 24 | sphere | 94.369 | 15 | CaF2 |  |
| 25 | even asphere | 93.351 | 9.999 | air |  |
| 26 | even asphere | 115.073 | 47.374 | CaF2 |  |
| 27 | sphere | -373.527 | 37 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.270469E-08 | -2.618357E-12 | 4.062834E-16 | -5.211535E-20 | 3.766459E-24 | -1.147383E-28 |
| 3 | 0 | 4.411046E-09 | -5.444659E-13 | -4.482642E-17 | 1.266365E-19 | -1.67644E-23 | 2.20645E-27 |
| 5 | 0.9780048 | 1.163827E-08 | 2.61672E-13 | -9.065597E-19 | 1.119604E-20 | -9.52037E-25 | 9.545144E-29 |
| 7 | 0 | 4.411046E-09 | -5.444659E-13 | -4.482642E-17 | 1.266365E-19 | -1.67644E-23 | 2.20645E-27 |
| 8 | -1.539537 | 3.7869E-09 | -9.453622E-14 | 3.248795E-18 | -2.012056E-22 | 1.042016E-26 | -2.633116E-31 |
| 9 | 0 | -4.149266E-09 | 2.307771E-15 | -1.751852E-21 | -1.21313E-24 | 1.190683E-29 | -3.996052E-35 |
| 11 | -3.776756 | -4.342111E-10 | -2.3944E-15 | 5.496039E-20 | -1.406823E-24 | 1.831918E-29 | -9.56267E-35 |
| 12 | 0 | -1.673853E-09 | -3.28173E-12 | 6.683323E-16 | -8.393102E-20 | 4.958336E-24 | -1.328994E-28 |
| 14 | -3.600157 | -3.076829E-08 | -3.30955E-12 | 6.132785E-16 | -1.002042E-19 | 7.328052E-24 | -3.110175E-28 |
| 16 | 0 | -1.673853E-09 | -3.28173E-12 | 6.683323E-16 | -8.393102E-20 | 4.958336E-24 | -1.328994E-28 |
| 19 | 0 | 1.130381E-08 | 1.048332E-12 | -2.689716E-16 | 1.609677E-20 | -7.303308E-25 | 3.91587E-29 |
| 20 | 0 | -2.363339E-08 | -1.791151E-12 | -4.488565E-16 | -3.302356E-20 | -6.049533E-25 | -2.11023E-29 |
| 22 | 0 | 4.460228E-09 | -2.267365E-12 | -2.653562E-16 | 2.051402E-20 | 5.955447E-23 | -4.660843E-27 |
| 25 | 0 | 3.016193E-07 | 2.151092E-11 | -3.603828E-16 | -2.089239E-18 | 7.756637E-22 | -7.997079E-27 |
| 26 | 0 | 2.718387E-07 | 2.254954E-11 | -7.855692E-16 | -2.167393E-18 | 7.445927E-22 | -4.578951E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 37 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 10 to 20 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
