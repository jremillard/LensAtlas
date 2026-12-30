# Lithography lens for the i-line, 1:1, large field, design N342a

- lens: US12743022B2/table-3
- source: US12743022B2
- example: Tables 3 and 3A, design N342a, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.18
- wavelength_um: 0.3655
- reading: AI

## Description

A lens by Carl Zeiss SMT that copies a whole mask of 104 by 132 mm at its own size with light of
365.5 nm, from the patent "Projection lens, projection exposure apparatus and projection exposure
method". Its two halves are mirror images of each other about the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 365.5 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.96 from surface 1.
- Stop: surface 23.
- Aperture: numerical aperture 0.18.
- Field: object heights up to 84.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -152.507 | 19.482 | 1.474477 | asphere |
| 2 | -299.336 | 1 | air | asphere |
| 3 | 330.75 | 46.756 | 1.474477 |  |
| 4 | -266.521 | 36.322 | air |  |
| 5 | 205.579 | 26.444 | 1.619068 |  |
| 6 | 1122.671 | 67.004 | air |  |
| 7 | -486.776 | 6.997 | 1.474477 |  |
| 8 | 227.711 | 11.969 | air |  |
| 9 | 1387.683 | 18.089 | 1.474477 |  |
| 10 | -170.878 | 15.194 | air | asphere |
| 11 | -105.571 | 6.999 | 1.474477 |  |
| 12 | 188.53 | 33.004 | air |  |
| 13 | -682.872 | 20.113 | 1.474477 | asphere |
| 14 | -178.054 | 28.329 | air |  |
| 15 | -97.114 | 6.998 | 1.619068 |  |
| 16 | 4591.627 | 6.761 | air |  |
| 17 | -1604.813 | 31.793 | 1.474477 |  |
| 18 | -148.65 | 0.993 | air |  |
| 19 | -963.024 | 27.129 | 1.474477 |  |
| 20 | -188.861 | 0.998 | air |  |
| 21 | 2122.29 | 27.687 | 1.474477 |  |
| 22 | -252.641 | 2.991 | air |  |
| 23 | infinity | 2.991 | air | aperture stop |
| 24 | 252.641 | 27.687 | 1.474477 |  |
| 25 | -2122.29 | 0.998 | air |  |
| 26 | 188.861 | 27.129 | 1.474477 |  |
| 27 | 963.024 | 0.993 | air |  |
| 28 | 148.65 | 31.793 | 1.474477 |  |
| 29 | 1604.813 | 6.761 | air |  |
| 30 | -4591.627 | 6.998 | 1.619068 |  |
| 31 | 97.114 | 28.329 | air |  |
| 32 | 178.054 | 20.113 | 1.474477 |  |
| 33 | 682.872 | 33.004 | air | asphere |
| 34 | -188.53 | 6.999 | 1.474477 |  |
| 35 | 105.571 | 15.194 | air |  |
| 36 | 170.878 | 18.089 | 1.474477 | asphere |
| 37 | -1387.683 | 11.969 | air |  |
| 38 | -227.711 | 6.997 | 1.474477 |  |
| 39 | 486.776 | 67.004 | air |  |
| 40 | -1122.671 | 26.444 | 1.619068 |  |
| 41 | -205.579 | 36.322 | air |  |
| 42 | 266.521 | 46.756 | 1.474477 |  |
| 43 | -330.75 | 1 | air |  |
| 44 | 299.336 | 19.482 | 1.474477 | asphere |
| 45 | 152.507 | 56.96 | air | asphere |

Materials with their indices at 365.5, 364.5 and 366.5 nm: SILUV (fused silica) 1.474477 / 1.474623
/ 1.474332; LF5 1.619068 / 1.619457 / 1.618683.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.879678E-07 | -3.856109E-11 | -9.892283E-16 | 5.011228E-19 | -5.478951E-23 | 2.692253E-27 |
| 2 | 0 | 2.680864E-07 | -3.43217E-11 | 5.170746E-16 | 1.752725E-19 | -1.610997E-23 | 5.340503E-28 |
| 10 | 0 | 1.554667E-07 | 6.188552E-14 | 5.909591E-16 | -3.913635E-19 | 8.348405E-23 | -1.142445E-26 |
| 13 | 0 | 1.332664E-07 | 1.528943E-12 | -2.362353E-16 | 4.583681E-20 | -8.184644E-24 | 6.33055E-28 |
| 33 | 0 | -1.332664E-07 | -1.528943E-12 | 2.362353E-16 | -4.583681E-20 | 8.184644E-24 | -6.33055E-28 |
| 36 | 0 | -1.554667E-07 | -6.188552E-14 | -5.909591E-16 | 3.913635E-19 | -8.348405E-23 | 1.142445E-26 |
| 44 | 0 | -2.680864E-07 | 3.43217E-11 | -5.170746E-16 | -1.752725E-19 | 1.610997E-23 | -5.340503E-28 |
| 45 | 0 | -3.879678E-07 | 3.856109E-11 | 9.892283E-16 | -5.011228E-19 | 5.478951E-23 | -2.692253E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.0001 | printed | Table 7 |
| bf | paraxial image distance from the last surface |  | 56.96 | mm | 0.03 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 30 is printed 4591.627 and taken as -4591.627. The lens
  is a mirror image of itself about the stop, and surface 16 has 4591.627; with the minus sign the
  image distance follows to 0.01 mm, without it it is off by 30 mm.
- Traced in space, points on the axis and 42, 60 and 84 mm from it are sharp to 0.047 waves rms or
  better after focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
