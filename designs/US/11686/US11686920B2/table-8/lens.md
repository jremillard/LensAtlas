# Miniature camera lens, 6 elements, 3.244 mm

- lens: US11686920B2/table-8
- source: US11686920B2
- example: Table 7, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.244
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens
system". It has 6 elements and 10 aspheric surfaces. The focal length is 3.244 mm.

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
| 1 | 7.045 | 0.4 | 1.5348 / 55.72 | element 1, asphere |
| 2 | 1.938 | 1.725 | air | asphere |
| 3 | -3.044 | 1.382 | 1.6612 / 20.35 | element 2, asphere |
| 4 | -4.628 | 0.179 | air | asphere |
| 5 | infinity | -0.079 | air | stop |
| 6 | 11.199 | 1.121 | 1.6968 / 55.41 | element 3 |
| 7 | -6.137 | 1.56 | air |  |
| 8 | 8.442 | 2.055 | 1.5348 / 55.72 | element 4, asphere |
| 9 | -2.953 | 0.1 | air | asphere |
| 10 | -9.796 | 0.653 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 4.95 | 0.1 | air | asphere |
| 12 | 4.897 | 1.568 | 1.5348 / 55.72 | element 6, asphere |
| 13 | 34.953 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 1.786 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.681703 | 2.013E-03 | -2.88E-04 | 2.5E-05 | 0 |
| 2 | 0.061406 | -3.88E-04 | 5.18E-04 | -3.89E-04 | 0 |
| 3 | 0.5422 | 4.976E-03 | 1.34E-04 | 0 | 0 |
| 4 | -0.211763 | 2.146E-03 | -1.67E-04 | 0 | 0 |
| 8 | -22.17865 | 7.454E-03 | -6.45E-04 | 1.1E-05 | 0 |
| 9 | -2.361881 | 1.728E-03 | -2.64E-04 | 1.4E-05 | 0 |
| 10 | 3.825378 | -6.65E-03 | -1.13E-04 | 1.64E-04 | -1.1E-05 |
| 11 | -1.851574 | -1.74E-03 | -8.1E-05 | 1.18E-04 | -9E-06 |
| 12 | -1.778214 | 7.8E-04 | -2.26E-04 | 1.2E-05 | 0 |
| 13 | 0.96103 | -1.1395E-02 | 1.474E-03 | -1.4E-04 | 5E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.244 | mm | 0.013 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
