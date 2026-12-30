# Lithography lens for the i-line, 1:1, large field, design N344a

- lens: US12743022B2/table-5
- source: US12743022B2
- example: Tables 5 and 5A, design N344a, in text.md
- type: lithography, lenses
- elements: 16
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

- Object at a distance of 66.365 from surface 1.
- Stop: surface 17.
- Aperture: numerical aperture 0.18.
- Field: object heights up to 84.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -199.533 | 15.802 | 1.474477 | asphere |
| 2 | -126.741 | 1.533 | air |  |
| 3 | 848.271 | 36.096 | 1.474477 |  |
| 4 | -367.658 | 19.01 | air | asphere |
| 5 | 407.5 | 21.07 | 1.474477 |  |
| 6 | 4053.676 | 85.043 | air | asphere |
| 7 | -187.8 | 18.098 | 1.474477 | asphere |
| 8 | 123.553 | 64.319 | air |  |
| 9 | 356.148 | 11.492 | 1.474477 | asphere |
| 10 | 463.241 | 39.181 | air |  |
| 11 | -108.121 | 7.128 | 1.619068 |  |
| 12 | 1824.505 | 1.404 | air |  |
| 13 | 1376.122 | 44.363 | 1.474477 | asphere |
| 14 | -157.381 | 4.552 | air |  |
| 15 | 443.299 | 56.019 | 1.474477 |  |
| 16 | -163.323 | 0.498 | air | asphere |
| 17 | infinity | 0.498 | air | aperture stop |
| 18 | 163.323 | 56.019 | 1.474477 | asphere |
| 19 | -443.299 | 4.552 | air |  |
| 20 | 157.381 | 44.363 | 1.474477 |  |
| 21 | -1376.122 | 1.404 | air | asphere |
| 22 | -1824.505 | 7.128 | 1.619068 |  |
| 23 | 108.121 | 39.181 | air |  |
| 24 | -463.241 | 11.492 | 1.474477 |  |
| 25 | -356.148 | 64.319 | air | asphere |
| 26 | -123.553 | 18.098 | 1.474477 |  |
| 27 | 187.8 | 85.043 | air | asphere |
| 28 | -4053.676 | 21.07 | 1.474477 | asphere |
| 29 | -407.5 | 19.01 | air |  |
| 30 | 367.658 | 36.096 | 1.474477 | asphere |
| 31 | -848.271 | 1.533 | air |  |
| 32 | 126.741 | 15.802 | 1.474477 |  |
| 33 | 199.533 | 66.365 | air | asphere |

Materials with their indices at 365.5, 364.5 and 366.5 nm: SILUV (fused silica) 1.474477 / 1.474623
/ 1.474332; LF5 1.619068 / 1.619457 / 1.618683.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.865767E-08 | -1.676923E-11 | -1.780786E-16 | 1.7918E-19 | -2.730495E-23 | 1.396583E-27 |
| 4 | 0 | 1.477249E-07 | -3.7935E-11 | 1.545914E-15 | 9.815092E-20 | -1.12048E-23 | 2.974752E-28 |
| 6 | 0 | -2.970278E-07 | 4.747555E-11 | -4.137536E-15 | 3.652948E-19 | -2.909069E-23 | 1.237502E-27 |
| 7 | 0 | -4.029114E-07 | 4.815137E-11 | 2.983414E-15 | -1.759165E-18 | 2.561074E-22 | -1.281065E-26 |
| 9 | 0 | 1.507906E-07 | -1.584248E-11 | 8.832833E-16 | 5.232436E-20 | -9.661947E-24 | 7.970738E-28 |
| 13 | 0 | 2.119515E-08 | -3.529856E-13 | 3.632528E-16 | -4.860291E-20 | 2.514316E-24 | -4.97508E-29 |
| 16 | 0 | 3.831308E-08 | 1.19422E-12 | 3.596652E-17 | 1.645053E-21 | -7.774899E-26 | 2.819935E-30 |
| 18 | 0 | -3.831308E-08 | -1.19422E-12 | -3.596652E-17 | -1.645053E-21 | 7.774899E-26 | -2.819935E-30 |
| 21 | 0 | -2.119515E-08 | 3.529856E-13 | -3.632528E-16 | 4.860291E-20 | -2.514316E-24 | 4.97508E-29 |
| 25 | 0 | -1.507906E-07 | 1.584248E-11 | -8.832833E-16 | -5.232436E-20 | 9.661947E-24 | -7.970738E-28 |
| 27 | 0 | 4.029114E-07 | -4.815137E-11 | -2.983414E-15 | 1.759165E-18 | -2.561074E-22 | 1.281065E-26 |
| 28 | 0 | 2.970278E-07 | -4.747555E-11 | 4.137536E-15 | -3.652948E-19 | 2.909069E-23 | -1.237502E-27 |
| 30 | 0 | -1.477249E-07 | 3.7935E-11 | -1.545914E-15 | -9.815092E-20 | 1.12048E-23 | -2.974752E-28 |
| 33 | 0 | 3.865767E-08 | 1.676923E-11 | 1.780786E-16 | -1.7918E-19 | 2.730495E-23 | -1.396583E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.0001 | printed | Table 7 |
| bf | paraxial image distance from the last surface |  | 66.365 | mm | 0.03 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 2 is printed 126.741 and taken as -126.741. The lens is
  a mirror image of itself about the stop, and surface 32 has 126.741; with the minus sign the image
  distance follows to 0.03 mm, without it it is off by 30 mm.
- Traced in space, points on the axis and 42, 60 and 84 mm from it are sharp to 0.037 waves rms or
  better after focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
