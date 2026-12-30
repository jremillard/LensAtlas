# Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-11
- source: US6995918B2
- example: Example 11, Table 11, FIG. 18, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 12 lenses of calcium fluoride stand on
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

- Object at a distance of 50.962 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.65.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 549.485 | 18.225 | CaF2 |  |
| 2 | sphere | -348.358 | 404.377 | air |  |
| 3 | even asphere | -117.591 | 15 | CaF2 |  |
| 4 | sphere | -11246.509 | 21.694 | air |  |
| 5 | even asphere | -181.192 | -21.694 | mirror | concave mirror |
| 6 | sphere | -11246.509 | -15 | CaF2 |  |
| 7 | even asphere | -117.591 | -352.697 | air |  |
| 8 | even asphere | -2026.523 | -18.862 | CaF2 |  |
| 9 | sphere | 461.05 | -4.621 | air |  |
| 10 | even asphere | -376.405 | 4.621 | mirror | convex mirror |
| 11 | sphere | 461.05 | 18.862 | CaF2 |  |
| 12 | even asphere | -2026.523 | 398.89 | air |  |
| 13 | sphere | 1172.423 | 42.79 | CaF2 |  |
| 14 | even asphere | -501.353 | 0.404 | air |  |
| 15 | even asphere | 315.855 | 47.177 | CaF2 |  |
| 16 | sphere | 1252.99 | 3.907 | air |  |
| 17 | even asphere | 200.947 | 27.2 | CaF2 |  |
| 18 | sphere | 240.64 | 296.917 | air |  |
| 19 | sphere | -192.453 | 10 | CaF2 |  |
| 20 | even asphere | 602.106 | 179.501 | air |  |
| 21 | even asphere | -186.356 | 10 | CaF2 |  |
| 22 | sphere | 438.885 | 32.245 | air |  |
| 23 | sphere | 541.516 | 30.056 | CaF2 |  |
| 24 | even asphere | -149.805 | 8.704 | air |  |
| 25 | sphere | infinity | 45.181 | air | stop |
| 26 | even asphere | 179.275 | 33.86 | CaF2 |  |
| 27 | sphere | -370.567 | 9.275 | air |  |
| 28 | sphere | 94.992 | 43.811 | CaF2 |  |
| 29 | even asphere | 81.799 | 18.12 | air |  |
| 30 | even asphere | 68.314 | 41.095 | CaF2 |  |
| 31 | sphere | -681.697 | 30 | air |  |
| 32 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.57538E-08 | 7.817822E-13 | -5.883907E-16 | 1.371733E-19 | -1.760415E-23 | 8.84023E-28 |
| 3 | 0 | 1.832675E-08 | -2.154592E-13 | -1.520651E-16 | -8.218511E-21 | 6.179683E-25 | 8.769913E-28 |
| 5 | 0.8415167 | 1.15513E-08 | 1.103292E-13 | -1.409211E-17 | -1.720226E-21 | -5.814168E-26 | 4.284447E-29 |
| 7 | 0 | 1.832675E-08 | -2.154592E-13 | -1.520651E-16 | -8.218511E-21 | 6.179683E-25 | 8.769913E-28 |
| 8 | 0 | 2.539857E-09 | 6.897518E-13 | -2.70667E-16 | 2.977375E-20 | -1.502713E-24 | 2.475219E-29 |
| 10 | 0.65259 | -3.453255E-10 | 6.892838E-13 | -1.705759E-16 | 1.444644E-20 | -1.403417E-25 | -3.42282E-29 |
| 12 | 0 | 2.539857E-09 | 6.897518E-13 | -2.70667E-16 | 2.977375E-20 | -1.502713E-24 | 2.475219E-29 |
| 14 | 0 | -2.178001E-09 | 4.103517E-13 | -1.817801E-17 | 5.715837E-22 | -1.027112E-26 | 8.042716E-32 |
| 15 | 0 | 4.46348E-09 | 3.163776E-14 | 7.085203E-19 | 0 | 3.066558E-28 | 0 |
| 17 | 0 | -1.282492E-08 | 3.641378E-13 | -2.566752E-17 | 6.095086E-22 | -8.993226E-27 | -1.018383E-31 |
| 20 | 0 | 2.691714E-08 | 3.794681E-12 | 1.766293E-16 | -1.533138E-20 | 6.283744E-24 | -5.389611E-28 |
| 21 | 0 | -2.046926E-07 | 8.688717E-12 | 4.769864E-16 | -8.554569E-20 | 5.836557E-24 | -1.386454E-27 |
| 24 | 0 | 1.946135E-08 | 5.791056E-12 | -3.912959E-16 | 4.417233E-20 | -3.35901E-24 | 9.801933E-29 |
| 26 | 0 | 2.141413E-09 | -8.073433E-13 | -6.990201E-16 | 6.444734E-20 | -3.453019E-24 | 7.077619E-29 |
| 29 | 0 | -2.143697E-08 | 3.327692E-11 | -5.094587E-15 | 1.783172E-18 | -4.057529E-22 | 2.496099E-26 |
| 30 | 0 | -2.020052E-07 | -8.522637E-12 | -7.090867E-15 | 1.840499E-18 | -1.434596E-21 | -8.941485E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term A (A4) of surface 20 is printed as 2.891714e-08. 2.691714e-08 is used. Light
  from the edge of the field shows it: as printed the blur in the image is 9 micrometers there, with
  this value below 0.1 micrometer.
- Correction: five numbers of the table are misprinted. The lens at the first mirror is 16.000 thick
  on the way there and 15.000 on the way back, and 15 is taken. Its term C is e-016 and e-018, and
  e-016 is taken. The second term C of the surface with radius -2026.523 differs in the third digit,
  and the first one is taken.
- Correction: the radius of surface 30 is printed as 58.314. Only 68.314 works. The distance behind
  surface 24 is printed as 6.704. With 8.704 the image is at 30 and the whole length is 1430, as
  printed.
- Second patent: US7092168B2 prints the same table. The term A of surface 20 is 2.691714e-008 there
  and 2.891714e-008 here. With the first one the path difference falls from 0.29 to 0.01 wavelength,
  so it is taken.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 8.19 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
