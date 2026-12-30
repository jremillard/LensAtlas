# Camera lens, 7 elements, 14.198 mm, f/3.26

- lens: US11796760B2/table-17
- source: US11796760B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.198
- f_number: 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 14.198 mm at f/3.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.26 (focal length divided by entrance pupil diameter).
- Field: image heights up to 4.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 2.2 | 1.723 / 29.5 | element 1 |
| 3 | infinity | 2.2 | 1.723 / 29.5 | element 2 |
| 4 | infinity | 1.65 | air |  |
| 5 | 3.57 | 1.764 | 1.537 / 55.7 | element 3, asphere |
| 6 | -10.41 | 0.109 | air | asphere |
| 7 | -49.07 | 0.662 | 1.646 / 23.5 | element 4, asphere |
| 8 | 2.94 | 1.053 | air | asphere |
| 9 | 3.42 | 0.775 | 1.679 / 19.2 | element 5, asphere |
| 10 | 73.66 | 0.188 | air | asphere |
| 11 | 43.58 | 0.869 | 1.646 / 23.5 | element 6, asphere |
| 12 | 2.96 | 0.704 | air | asphere |
| 13 | 6.34 | 0.416 | 1.537 / 55.7 | element 7, asphere |
| 14 | 10.77 | 2.001 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 16 | infinity | 4.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -0.60618 | 8.3E-04 | 5E-05 | 0 | 0 | 0 | 0 |
| 6 | -1.21584 | 1.63E-03 | -1E-05 | 0 | 0 | 0 | 0 |
| 7 | -99 | -2.74E-03 | 5.3E-04 | 0 | 0 | 0 | 0 |
| 8 | 0.28176 | -5.63E-03 | 4.1E-04 | -3E-05 | 1E-05 | 0 | 0 |
| 9 | 0.46564 | -4.52E-03 | 7.9E-04 | -2E-05 | 0 | 0 | 0 |
| 10 | 22.60935 | -6.75E-03 | 1.35E-03 | 1E-05 | 6E-05 | 1E-05 | -1E-05 |
| 11 | 96.09024 | -5.23E-03 | 1.7E-04 | 4E-04 | -1E-05 | 1E-05 | -1E-05 |
| 12 | 0.3052 | -7.99E-03 | 2.53E-03 | 7.9E-04 | 2.4E-04 | -1.4E-04 | 0 |
| 13 | -1.50913 | -1.552E-02 | 2.68E-03 | 1.76E-03 | 0 | 1E-05 | 0 |
| 14 | -53.32311 | -5.24E-03 | 1.36E-03 | 1.1E-04 | 3.4E-04 | 2E-05 | -2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.198 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
