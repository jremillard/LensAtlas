# Lithography lens for the i-line, 1:1, large field, design N343a

- lens: US12743022B2/table-4
- source: US12743022B2
- example: Tables 4 and 4A, design N343a, in text.md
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

- Object at a distance of 57.8 from surface 1.
- Stop: surface 23.
- Aperture: numerical aperture 0.18.
- Field: object heights up to 84.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -139.359 | 23.493 | 1.474477 | asphere |
| 2 | -317.928 | 0.999 | air | asphere |
| 3 | 324.384 | 47.144 | 1.474477 |  |
| 4 | -284.373 | 29.328 | air |  |
| 5 | 152.215 | 47.512 | 1.474477 |  |
| 6 | -898.785 | 38.018 | air |  |
| 7 | -224.903 | 6.999 | 1.474477 |  |
| 8 | 211.078 | 19.405 | air |  |
| 9 | 363.178 | 20.33 | 1.474477 |  |
| 10 | -234.067 | 24.784 | air | asphere |
| 11 | -135.545 | 6.997 | 1.474477 |  |
| 12 | 170.803 | 38.01 | air |  |
| 13 | -1050.726 | 13.849 | 1.474477 | asphere |
| 14 | -305.455 | 22.876 | air |  |
| 15 | -95.19 | 6.998 | 1.619068 |  |
| 16 | -10858.385 | 6.731 | air |  |
| 17 | -1032.176 | 31.098 | 1.474477 |  |
| 18 | -136.299 | 1.014 | air |  |
| 19 | -1050.186 | 26.605 | 1.474477 |  |
| 20 | -184.274 | 1.048 | air |  |
| 21 | 1483.193 | 25.695 | 1.474477 |  |
| 22 | -264.183 | 3.281 | air |  |
| 23 | infinity | 3.281 | air | aperture stop |
| 24 | 264.183 | 25.695 | 1.474477 |  |
| 25 | -1483.193 | 1.048 | air |  |
| 26 | 184.274 | 26.605 | 1.474477 |  |
| 27 | 1050.186 | 1.014 | air |  |
| 28 | 136.299 | 31.098 | 1.474477 |  |
| 29 | 1032.176 | 6.731 | air |  |
| 30 | 10858.385 | 6.998 | 1.619068 |  |
| 31 | 95.19 | 22.876 | air |  |
| 32 | 305.455 | 13.849 | 1.474477 |  |
| 33 | 1050.726 | 38.01 | air | asphere |
| 34 | -170.803 | 6.997 | 1.474477 |  |
| 35 | 135.545 | 24.784 | air |  |
| 36 | 234.067 | 20.33 | 1.474477 | asphere |
| 37 | -363.178 | 19.405 | air |  |
| 38 | -211.078 | 6.999 | 1.474477 |  |
| 39 | 224.903 | 38.018 | air |  |
| 40 | 898.785 | 47.512 | 1.474477 |  |
| 41 | -152.215 | 29.328 | air |  |
| 42 | 284.373 | 47.144 | 1.474477 |  |
| 43 | -324.384 | 0.999 | air |  |
| 44 | 317.928 | 23.493 | 1.474477 | asphere |
| 45 | 139.359 | 57.8 | air | asphere |

Materials with their indices at 365.5, 364.5 and 366.5 nm: SILUV (fused silica) 1.474477 / 1.474623
/ 1.474332; LF5 1.619068 / 1.619457 / 1.618683.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.502414E-07 | -4.134066E-11 | -1.009207E-15 | 5.203906E-19 | -5.751903E-23 | 2.870459E-27 |
| 2 | 0 | 2.926858E-07 | -3.546123E-11 | 4.957139E-16 | 1.734823E-19 | -1.529489E-23 | 4.714738E-28 |
| 10 | 0 | 1.351396E-07 | 4.038608E-12 | -2.48771E-16 | 1.551639E-20 | -1.405004E-23 | 3.258394E-29 |
| 13 | 0 | 9.457687E-08 | 2.360083E-12 | -1.11083E-16 | 9.206137E-21 | -1.990656E-24 | 2.67865E-28 |
| 33 | 0 | -9.457687E-08 | -2.360083E-12 | 1.11083E-16 | -9.206137E-21 | 1.990656E-24 | -2.67865E-28 |
| 36 | 0 | -1.351396E-07 | -4.038608E-12 | 2.48771E-16 | -1.551639E-20 | 1.405004E-23 | -3.258394E-29 |
| 44 | 0 | -2.926858E-07 | 3.546123E-11 | -4.957139E-16 | -1.734823E-19 | 1.529489E-23 | -4.714738E-28 |
| 45 | 0 | -4.502414E-07 | 4.134066E-11 | 1.009207E-15 | -5.203906E-19 | 5.751903E-23 | -2.870459E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.0001 | printed | Table 7 |
| bf | paraxial image distance from the last surface |  | 57.8 | mm | 0.03 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space, points on the axis and 42, 60 and 84 mm from it are sharp to 0.065 waves rms or
  better after focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
