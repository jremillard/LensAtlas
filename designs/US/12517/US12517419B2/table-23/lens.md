# Camera lens, 3 elements, 21 mm

- lens: US12517419B2/table-23
- source: US12517419B2
- example: Table 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 3 elements and 4 aspheric surfaces. The focal length is 21 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.364 | 2 | 1.498 / 81.6 | element 1 |
| 3 | -19.328 | 0.3 | air |  |
| 4 | -85.135 | 0.703 | 1.537 / 55.7 | element 2, asphere |
| 5 | 21.371 | 0.3 | air | asphere |
| 6 | 5.133 | 0.625 | 1.571 / 37.4 | element 3, asphere |
| 7 | 3.104 | 1 | air | asphere |
| 8 | infinity | 2.5 | 1.519 / 64.2 | filter or cover glass |
| 9 | infinity | 14 | 1.519 / 64.2 | filter or cover glass |
| 10 | infinity | 3.5 | 1.519 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 13 | infinity | 0.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 88.493 | -2E-04 | -6E-05 |
| 5 | -10.109 | 2E-03 | -2E-04 |
| 6 | -4.311 | -5E-04 | -1E-04 |
| 7 | -1.187 | -3E-03 | 2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.106 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
