# Camera lens, 4 elements, 27.188 mm

- lens: US12411320B2/table-9
- source: US12411320B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.188
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 27.188 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 4.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.818 | 1.795 | 1.537 / 55.7 | element 1, asphere |
| 2 | 25.349 | 0.1 | air | asphere |
| 3 | 20.693 | 1.159 | 1.667 / 20.3 | element 2, asphere |
| 4 | 26.185 | 0.1 | air | asphere |
| 5 | 9.53363 | 0.811 | 1.537 / 55.7 | element 3, asphere |
| 6 | 15.1724 | 0.103 | air | asphere |
| 7 | 28.8904 | 0.405 | 1.619 / 26.0 | element 4, asphere |
| 8 | 5.47386 | 1.5 | air | asphere |
| 9 | infinity | 3.75 | 1.518 / 64.2 | filter or cover glass |
| 10 | infinity | 17.25 | 1.518 / 64.2 | filter or cover glass |
| 11 | infinity | 4.5 | 1.518 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 0.21 | 1.518 / 64.2 | filter or cover glass |
| 14 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.344928349 | 9.70164E-05 | 2.73181E-05 | -4.91204E-06 | 9.3407E-07 | -8.39693E-08 | 2.35343E-09 | -5.10444E-11 | 2.31185E-11 | -1.5758E-12 |
| 2 | 0 | -1.76601E-05 | -2.14958E-06 | -2.90562E-07 | -8.86232E-09 | 1.21392E-09 | 1.51258E-10 | -5.95195E-13 | -1.48893E-12 | -1.59842E-13 |
| 3 | 0 | 2.55457E-05 | 6.19014E-06 | 8.79374E-07 | 6.91697E-08 | 3.18914E-09 | 1.24428E-10 | 2.71575E-11 | 6.20088E-12 | 8.88953E-13 |
| 4 | -99 | -1.531536E-03 | 2.042309E-03 | -8.63204E-04 | 2.07981E-04 | -2.99433E-05 | 2.68181E-06 | -1.43975E-07 | 3.15609E-09 | 7.55353E-11 |
| 5 | -11.7 | -2.948E-03 | 2.041E-03 | -6.022E-04 | -1.099E-05 | 4.42323E-05 | -1.05033E-05 | 1.13117E-06 | -5.9262E-08 | 1.22222E-09 |
| 6 | 0 | 6.24731E-05 | 1.08429E-05 | 1.98602E-06 | 2.64153E-07 | 1.79879E-08 | -3.00074E-09 | -1.53564E-09 | -4.38528E-10 | -1.07522E-10 |
| 7 | 0 | -1.03984E-04 | -1.15055E-05 | -1.68379E-06 | -2.29467E-07 | -2.61396E-08 | -1.60817E-09 | 1.86611E-10 | -8.04452E-11 | -1.71932E-11 |
| 8 | 0.59 | -1.125E-03 | -1.025E-03 | 1.389E-03 | -9.991E-04 | 3.9859E-04 | -9.29334E-05 | 1.25407E-05 | -9.0042E-07 | 2.64504E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.188 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
