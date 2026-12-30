# Miniature camera lens, 6 elements, 3.23 mm

- lens: US11686920B2/table-11
- source: US11686920B2
- example: Table 10, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens
system". It has 6 elements and 10 aspheric surfaces. The focal length is 3.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.604 | 0.4 | 1.5348 / 55.72 | element 1, asphere |
| 2 | 1.878 | 1.625 | air | asphere |
| 3 | -3.112 | 1.562 | 1.6612 / 20.35 | element 2, asphere |
| 4 | -4.327 | 0.172 | air | asphere |
| 5 | infinity | -0.072 | air | stop |
| 6 | 12.201 | 1.119 | 1.6968 / 55.41 | element 3 |
| 7 | -6.172 | 1.342 | air |  |
| 8 | 18.042 | 1.746 | 1.5348 / 55.72 | element 4, asphere |
| 9 | -2.939 | 0.1 | air | asphere |
| 10 | -7.26 | 0.593 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 6.556 | 0.1 | air | asphere |
| 12 | 5.226 | 1.649 | 1.5348 / 55.72 | element 6, asphere |
| 13 | -38.415 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 17 | infinity | 2.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -7.681703 | 1.478E-03 | -1.52E-04 | 1.1E-05 |
| 2 | 0.061406 | -7.81E-04 | 7.9E-05 | -2.56E-04 |
| 3 | 0.5422 | 4.871E-03 | 2.94E-04 | 0 |
| 4 | -0.211763 | 3.197E-03 | -1.92E-04 | 0 |
| 8 | -22.17865 | 6.723E-03 | -3.93E-04 | -1.6E-05 |
| 9 | -2.361881 | 9.13E-04 | -1.16E-04 | -4E-06 |
| 10 | 3.825378 | -3.579E-03 | 1.22E-04 | 4.9E-05 |
| 11 | -1.851574 | -4.21E-04 | 5.31E-04 | -3.1E-05 |
| 12 | -1.778214 | 2.51E-04 | 6.2E-05 | -9E-06 |
| 13 | 0.96103 | -7.494E-03 | 6.9E-04 | -3.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
