# Lithography lens with two mirrors, 157 nm, NA 0.75, table 4

- lens: US6757051B2/table-4
- source: US6757051B2
- example: Tables 4 and 5, in text.md
- type: lithography, mirrors and lenses
- elements: 31
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, manufacturing method thereof, and projection exposure apparatus". Two
mirrors with a hole in the middle fold the light on one straight axis. The light passes some
surfaces near the mirrors more than once, and the table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50.91283 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.1875.
- Field: not given in the text.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -3000 | 20.77738 | 1.56 |  |
| 2 | sphere | -187.1556 | 92.40346 | air |  |
| 3 | sphere | -558.99669 | 25.971725 | 1.56 |  |
| 4 | sphere | -210.93675 | 15.861605 | air |  |
| 5 | sphere | 263.61227 | 25.971725 | 1.56 |  |
| 6 | even asphere | 1257.9073 | 13.379506 | air |  |
| 7 | sphere | 150 | 29.526565 | 1.56 |  |
| 8 | sphere | 94.28503 | 30.499818 | air |  |
| 9 | sphere | 420.59234 | 20.8 | 1.56 |  |
| 10 | even asphere | 141.55197 | 13.169057 | air |  |
| 11 | sphere | 522.48173 | 20.722934 | 1.56 |  |
| 12 | sphere | 155.53167 | 6.108278 | air |  |
| 13 | sphere | 1055.46476 | 17.35912 | 1.56 |  |
| 14 | sphere | -130.14083 | 22.492621 | air |  |
| 15 | sphere | 671.87155 | 21.568896 | 1.56 |  |
| 16 | sphere | -160 | 37.130352 | air |  |
| 17 | even asphere | -225.56184 | 20.67795 | 1.56 |  |
| 18 | sphere | -101.07298 | 14.929386 | air |  |
| 19 | sphere | 156.60829 | 20 | 1.56 |  |
| 20 | sphere | 241.09685 | 3.949536 | air |  |
| 21 | sphere | 191.75976 | 20.77738 | 1.56 |  |
| 22 | sphere | 480.1799 | 3.469721 | air |  |
| 23 | sphere | 127.28576 | 33.411885 | 1.56 |  |
| 24 | even asphere | -1587.54253 | 29.129562 | air |  |
| 25 | sphere | 238.26996 | 35.886388 | air |  |
| 26 | sphere | 376.45128 | 25.60916 | 1.56 |  |
| 27 | even asphere | 150.58157 | 97.992889 | air |  |
| 28 | even asphere | -194.22167 | 25.60916 | 1.56 |  |
| 29 | sphere | -1120.36909 | 31.786896 | air |  |
| 30 | sphere | -246.29797 | -31.786896 | mirror | mirror |
| 31 | sphere | -1120.36909 | -25.60916 | 1.56 |  |
| 32 | even asphere | -194.22167 | -97.992889 | air |  |
| 33 | even asphere | 150.58157 | -25.60916 | 1.56 |  |
| 34 | sphere | 376.45128 | -35.886388 | air |  |
| 35 | sphere | 238.26996 | 35.886388 | mirror | mirror |
| 36 | sphere | 376.45128 | 25.60916 | 1.56 |  |
| 37 | even asphere | 150.58157 | 97.992889 | air |  |
| 38 | even asphere | -194.22167 | 25.60916 | 1.56 |  |
| 39 | sphere | -1120.36909 | 31.786896 | air |  |
| 40 | sphere | -246.29797 | 31.010448 | air |  |
| 41 | even asphere | -3000 | 43.702739 | 1.56 |  |
| 42 | sphere | -126.02993 | 5.832116 | air |  |
| 43 | sphere | -506.82326 | 18.699642 | 1.56 |  |
| 44 | sphere | 619.13207 | 26.763769 | air |  |
| 45 | even asphere | -1377.0022 | 44.048046 | 1.56 |  |
| 46 | sphere | -126.12121 | 5.581666 | air |  |
| 47 | sphere | -3000 | 31.16607 | 1.56 |  |
| 48 | sphere | -211.50805 | 101.102525 | air |  |
| 49 | sphere | -404.56272 | 18.699642 | 1.56 |  |
| 50 | sphere | 3000 | 18 | air |  |
| 51 | sphere | 321.09183 | 25 | 1.56 |  |
| 52 | even asphere | 3000 | 31.2 | air |  |
| 53 | sphere | infinity | 32.963838 | air | stop |
| 54 | sphere | 179.49045 | 30.535668 | 1.56 |  |
| 55 | sphere | 3000 | 42.026705 | air |  |
| 56 | sphere | 228.90738 | 20.198128 | 1.56 |  |
| 57 | even asphere | 3000 | 1.123733 | air |  |
| 58 | sphere | 100.73952 | 33.183232 | 1.56 |  |
| 59 | sphere | 1100 | 6.964116 | air |  |
| 60 | even asphere | -2754.4302 | 15 | 1.56 |  |
| 61 | sphere | 493.2139 | 6.009195 | air |  |
| 62 | sphere | 164.38322 | 40.068312 | 1.56 |  |
| 63 | sphere | 2793.72651 | 13.234625 | air |  |
| 64 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.14199E-08 | 1.01382E-12 | -5.0722E-18 | 4.10909E-21 |
| 6 | 0 | -3.55346E-08 | 2.93775E-12 | 5.14678E-18 | 1.70581E-20 |
| 10 | 0 | -1.37576E-07 | -4.30519E-11 | 9.94337E-15 | -4.68002E-18 |
| 17 | 0 | -1.44554E-07 | 1.06034E-11 | -9.46352E-16 | 9.59437E-21 |
| 24 | 0 | 2.23492E-07 | 3.83833E-12 | -1.9422E-15 | 1.06429E-18 |
| 27 | 0 | -1.61976E-08 | -5.84652E-13 | -1.93271E-17 | -6.50552E-22 |
| 28 | 0 | 1.32322E-08 | 6.73254E-13 | 2.56289E-17 | 4.13237E-22 |
| 32 | 0 | 1.32322E-08 | 6.73254E-13 | 2.56289E-17 | 4.13237E-22 |
| 33 | 0 | -1.61976E-08 | -5.84652E-13 | -1.93271E-17 | -6.50552E-22 |
| 37 | 0 | -1.61976E-08 | -5.84652E-13 | -1.93271E-17 | -6.50552E-22 |
| 38 | 0 | 1.32322E-08 | 6.73254E-13 | 2.56289E-17 | 4.13237E-22 |
| 41 | 0 | -2.41471E-07 | -1.897E-11 | 1.50133E-15 | -6.00549E-19 |
| 45 | 0 | -5.02983E-08 | 3.6301E-12 | -1.33698E-17 | -2.78297E-21 |
| 52 | 0 | 2.62291E-08 | 1.74496E-12 | 7.26166E-17 | -1.25632E-21 |
| 57 | 0 | 1.18587E-08 | -2.20599E-12 | 9.04169E-17 | -8.14939E-21 |
| 60 | 0 | -1.82017E-08 | -8.84609E-12 | 7.15263E-16 | -1.61609E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: B (A6) of the aspheric surface ASP7 (surfaces 28, 32 and 38) is printed as 0.613254e-12.
  0.673254e-12 is used. Only so do the rays meet in one point.
- Index of the calcium fluoride: 1.56, as in the first embodiment. The magnification and the image
  distance follow from it.
- With this correction the path difference on the axis at NA 0.75 is 0.022 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: the term B of surface 24 is printed as 0.883833 x 10^-11. With 0.383833 x
  10^-11 the blur at the edge of the field is 0.8 um, as printed 8 um.
