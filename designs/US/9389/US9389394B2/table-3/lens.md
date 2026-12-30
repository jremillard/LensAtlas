# Miniature camera lens, 6 elements, 4.54624 mm

- lens: US9389394B2/table-3
- source: US9389394B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54624
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
6 elements and 12 aspheric surfaces. The focal length is 4.54624 mm.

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
| 2 | 2.8893 | 0.625 | 1.547 / 56.1 | element 1, asphere |
| 3 | -7.3470 | 0.107 | air | asphere |
| 4 | -10.5861 | 0.473 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.4370 | 0.1 | air | asphere |
| 6 | -2.4570 | 0.412 | 1.620 / 25.6 | element 3, asphere |
| 7 | -26.8284 | 0.611 | air | asphere |
| 8 | -1.6147 | 0.758 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.8828 | 0.1 | air | asphere |
| 10 | 3.4703 | 0.585 | 1.547 / 56.1 | element 5, asphere |
| 11 | 3.2632 | 0.179 | air | asphere |
| 12 | 2.0312 | 0.813 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.5838 | 0.324 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 0.752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.7E-02 | -8E-03 | -4.2E-02 | 3.5E-02 | -2.6E-02 |
| 3 | 22.826 | -3.3E-02 | -1.9E-02 | -3.2E-02 | 2.2E-02 | -8E-03 |
| 4 | 48.822 | -1.7E-02 | -4E-03 | -2.6E-02 | 2.6E-02 | -4E-03 |
| 5 | -1.217 | -2.1E-02 | 8E-03 | -1.5E-02 | 1.9E-02 | -5E-03 |
| 6 | 0 | 2.9E-02 | -1.8E-02 | 1.2E-02 | 7E-03 | -3E-03 |
| 7 | 0 | 3.3E-02 | -2.1E-02 | 1.1E-02 | -2E-03 | 1E-03 |
| 8 | -4.365 | -8.3E-02 | 6.1E-02 | -2E-02 | 9E-03 | -2E-03 |
| 9 | -0.566 | -2.6E-02 | 4.4E-02 | -1.5E-02 | 7E-03 | -1E-03 |
| 10 | -4.491 | -6E-03 | -1E-03 | 0 | 0 | 0 |
| 11 | -5.958 | -3E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -6.787 | -7.3E-02 | 2.6E-02 | -6E-03 | 1E-03 | 0 |
| 13 | -4.677 | -5E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54624 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
