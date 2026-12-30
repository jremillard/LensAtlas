# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-8
- source: US6995918B2
- example: Example 8, Table 8, FIG. 15, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 10 lenses of calcium fluoride stand on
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
- Stop: surface 19.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 283.541 | 20.452 | CaF2 |  |
| 2 | even asphere | -1053.836 | 121.738 | air |  |
| 3 | sphere | 387.92 | 5 | CaF2 |  |
| 4 | even asphere | 229.873 | 124.483 | air |  |
| 5 | even asphere | -291.995 | -124.483 | mirror | concave mirror |
| 6 | even asphere | 229.873 | -5 | CaF2 |  |
| 7 | sphere | 387.92 | -91.603 | air |  |
| 8 | even asphere | 881.192 | 91.603 | mirror | concave mirror |
| 9 | sphere | 387.92 | 5 | CaF2 |  |
| 10 | even asphere | 229.873 | 134.534 | air |  |
| 11 | sphere | 1316.372 | 24.857 | CaF2 |  |
| 12 | even asphere | -643.793 | 0.1 | air |  |
| 13 | sphere | 290.336 | 45.391 | CaF2 |  |
| 14 | sphere | -3338.651 | 27.518 | air |  |
| 15 | even asphere | 268.455 | 38.225 | CaF2 |  |
| 16 | sphere | 708.139 | 372.871 | air |  |
| 17 | sphere | 145.801 | 15 | CaF2 |  |
| 18 | even asphere | 87.306 | 105.457 | air |  |
| 19 | sphere | infinity | 20 | air | stop |
| 20 | sphere | 794.943 | 80.807 | CaF2 |  |
| 21 | even asphere | -245.392 | 1.206 | air |  |
| 22 | even asphere | 219.487 | 25.203 | CaF2 |  |
| 23 | sphere | -440.29 | 0.297 | air |  |
| 24 | even asphere | 156.783 | 20.641 | CaF2 |  |
| 25 | sphere | 3004.077 | 0.391 | air |  |
| 26 | sphere | 91.029 | 52.047 | CaF2 |  |
| 27 | even asphere | 147.896 | 36.1 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.670163E-08 | -7.56455E-13 | 7.64031E-17 | -8.895236E-21 | 1.090188E-24 | -5.939842E-29 |
| 4 | 0 | -2.210204E-08 | 3.615438E-12 | -2.715457E-16 | 1.987678E-20 | -1.063676E-24 | 2.691088E-30 |
| 5 | -1.61289 | 2.100848E-08 | 2.048446E-13 | -9.687279E-17 | 9.141985E-21 | -5.265028E-25 | 1.391005E-29 |
| 6 | 0 | -2.210204E-08 | 3.615438E-12 | -2.715457E-16 | 1.987678E-20 | -1.063676E-24 | 2.691088E-30 |
| 8 | 2.782076 | 1.10841E-08 | 8.595356E-13 | -4.263225E-17 | -8.502443E-20 | 2.574157E-23 | -2.657189E-27 |
| 10 | 0 | -2.210204E-08 | 3.615438E-12 | -2.715457E-16 | 1.987678E-20 | -1.063676E-24 | 2.691088E-30 |
| 12 | 0 | 4.440282E-09 | -3.62114E-13 | 2.360928E-18 | 9.305637E-23 | -7.57479E-27 | 1.413732E-31 |
| 15 | 0 | -1.135774E-08 | -4.288698E-13 | 6.421899E-18 | -2.225858E-22 | 2.852148E-28 | 7.381569E-32 |
| 18 | 0 | 1.483922E-07 | 1.741862E-11 | 2.79532E-15 | 3.49128E-19 | 8.679435E-24 | 1.093535E-26 |
| 21 | 0 | 1.354475E-08 | -3.828203E-12 | -1.671056E-16 | 3.582427E-20 | -2.719953E-24 | 1.131354E-28 |
| 22 | 0 | -1.099866E-08 | -2.113914E-12 | -4.900979E-16 | 4.480872E-20 | 2.024346E-25 | -8.88805E-29 |
| 24 | 0 | -2.754027E-08 | -3.324771E-12 | 1.073083E-16 | 5.780353E-20 | -1.09984E-23 | 2.651758E-28 |
| 27 | 0 | -2.478578E-08 | 1.119494E-11 | -4.674713E-14 | 1.755113E-17 | -5.370134E-21 | 8.559204E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 36.1 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 8.4 to 14 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
