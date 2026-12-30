# Camera lens, 6 elements, 11.9 mm, f/1.85

- lens: US9594232B2/table-1
- source: US9594232B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.9
- f_number: 1.85
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY ENTERPRISE CO., LTD. from the patent "Optical lens". It has 6 elements and
12 aspheric surfaces. The focal length is 11.9 mm at f/1.85, with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.538 | 1.17 | 1.85 / 40 | element 1, asphere |
| 2 | 13.616 | 0.64 | air | asphere |
| 3 | -37.808 | 0.45 | 1.61 / 26.65 | element 2, asphere |
| 4 | 10.837 | 0.2 | air | asphere |
| 5 | 8.223 | 2.89 | 1.535 / 57 | element 3, asphere |
| 6 | -6.619 | 0.1 | air | asphere |
| 7 | 7.736 | 1.37 | 1.64 / 24 | element 4, asphere |
| 8 | 4.735 | 2.67 | air | asphere |
| 9 | -27.026 | 2.44 | 1.535 / 57 | element 5, asphere |
| 10 | -3.136 | 0.27 | air | asphere |
| 11 | -93.453 | 0.95 | 1.535 / 57 | element 6, asphere |
| 12 | 2.897 | 1.05 | air | asphere |
| 13 | infinity | 0.3 | 1.5233 / 54.517 | filter or cover glass |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5167 / 64.167 | filter or cover glass |
| 16 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.61 | 1.2E-03 | -9.595E-05 | 6.236E-06 | -3.756E-07 | 1.425E-08 | 0 |
| 2 | 0 | -8.54E-04 | -4.1834E-05 | 1.7561E-05 | -1.3581E-06 | 3.62E-08 | 0 |
| 3 | -44.74554 | 1.193E-03 | -9.144E-05 | 6.472E-06 | -4.15E-07 | -1.2525E-08 | 0 |
| 4 | 2.981823 | 1.234E-03 | -6.816E-05 | -3.177E-06 | 2.98E-08 | 1.719E-09 | 0 |
| 5 | 0 | -1.038E-03 | -2.47E-05 | 3.5952E-06 | -2.063E-07 | 3.568E-09 | 0 |
| 6 | -10.5108 | -3.03E-03 | 1.286E-04 | -8.939E-06 | 3.2E-07 | -6.6E-09 | 0 |
| 7 | -1.021439 | -9.023E-04 | 4.1594E-05 | -2.4416E-07 | -6.682E-09 | -8.021E-10 | 0 |
| 8 | -5.519108 | 2.447086E-03 | -1.2675082E-04 | 8.0085112E-06 | -2.1787441E-07 | 1.8467446E-09 | 0 |
| 9 | -3.885656 | 3.165E-04 | -1.261E-04 | 1.1283E-05 | -6.9186E-07 | 1.8303E-08 | -1.866E-10 |
| 10 | -6.748573 | -1.632E-03 | -1.4E-04 | 2.298E-05 | -1.294E-06 | 2.536E-08 | -3.213E-11 |
| 11 | 0 | -5.5E-03 | -1.69E-04 | 4.7655E-05 | -3.2E-06 | 9.046E-08 | -8.894E-10 |
| 12 | -7.198051 | -4.34E-03 | 2.174E-04 | -7.4581E-06 | 1.324E-07 | -1.03253E-09 | 1.2604E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.9 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
