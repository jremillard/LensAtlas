# Miniature camera lens, 6 elements, 4.92889 mm

- lens: US9389394B2/table-1
- source: US9389394B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.92889
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
6 elements and 12 aspheric surfaces. The focal length is 4.92889 mm.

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
| 1 | infinity | 0.03 | air |  |
| 2 | 2.9554 | 0.646 | 1.547 / 56.1 | element 1, asphere |
| 3 | -6.6437 | 0.131 | air | asphere |
| 4 | -9.0714 | 0.45 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.5254 | 0.1 | air | asphere |
| 6 | -2.5086 | 0.47 | 1.620 / 25.6 | element 3, asphere |
| 7 | -21.3799 | 0.589 | air | asphere |
| 8 | -1.6520 | 0.792 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.9559 | 0.1 | air | asphere |
| 10 | 4.5230 | 0.545 | 1.547 / 56.1 | element 5, asphere |
| 11 | 4.1263 | 0.314 | air | asphere |
| 12 | 2.2566 | 0.927 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.6405 | 0.355 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.8E-02 | -8E-03 | -4.2E-02 | 3.6E-02 | -2.7E-02 |
| 3 | 2.323E+01 | -3.4E-02 | -1.9E-02 | -3.1E-02 | 2.3E-02 | -9E-03 |
| 4 | 4.7597E+01 | -1.7E-02 | -4E-03 | -2.7E-02 | 2.5E-02 | -3E-03 |
| 5 | -1.309E+00 | -2.1E-02 | 7E-03 | -1.6E-02 | 1.9E-02 | -6E-03 |
| 6 | 0 | 2.9E-02 | -1.7E-02 | 1.2E-02 | 7E-03 | -3E-03 |
| 7 | 0 | 3.3E-02 | -2.1E-02 | 1.1E-02 | -2E-03 | 1E-03 |
| 8 | -3.936E+00 | -8.4E-02 | 6E-02 | -2E-02 | 9E-03 | -2E-03 |
| 9 | 5.42E-01 | -2.6E-02 | 4.3E-02 | -1.6E-02 | 7E-03 | -1E-03 |
| 10 | -3.671E+00 | -4E-03 | -1E-03 | 0 | 0 | 0 |
| 11 | -6.912E+00 | -3E-03 | 0 | 0 | 0 | 0 |
| 12 | -6.461E+00 | -7.2E-02 | 2.6E-02 | -6E-03 | 1E-03 | 0 |
| 13 | -4.343E+00 | -4.9E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.92889 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
