# Camera lens, 5 elements, 19 mm

- lens: US11796760B2/table-7
- source: US11796760B2
- example: Table 7, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The focal length is 19 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 5.5 | 1.723 / 29.5 |  |
| 3 | infinity | 5.5 | 1.723 / 29.5 |  |
| 4 | infinity | 3 | air |  |
| 5 | 4.69 | 1.866 | 1.534 / 55.7 | element 1, asphere |
| 6 | -12.8 | 0.16 | air | asphere |
| 7 | -10.74 | 0.584 | 1.635 / 24 | element 2, asphere |
| 8 | 4.17 | 0.786 | air | asphere |
| 9 | 4.69 | 1.247 | 1.671 / 19.2 | element 3, asphere |
| 10 | 45.18 | 0.123 | air | asphere |
| 11 | 5.73 | 1.072 | 1.671 / 19.2 | element 4, asphere |
| 12 | 3.45 | 2.838 | air | asphere |
| 13 | 6.49 | 0.5 | 1.534 / 55.7 | element 5, asphere |
| 14 | 6.79 | 5.563 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 3.051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.59765 | 2.7E-04 | 2E-05 | 0 | 0 |
| 6 | 0 | 1.9E-03 | 3E-05 | -2E-05 | 0 |
| 7 | 0 | 1.11E-03 | 9E-05 | -3E-05 | 0 |
| 8 | 0 | -2.96E-03 | 3E-05 | -1E-05 | 0 |
| 9 | 0 | 2.2E-04 | -1E-05 | -2E-05 | 0 |
| 10 | 0 | -2.71E-03 | -1E-05 | -2E-05 | 0 |
| 11 | 0 | -6.88E-03 | -3.3E-04 | 5E-05 | 0 |
| 12 | 0 | -3.23E-03 | -1.9E-04 | 1E-04 | -1E-05 |
| 13 | 0 | -7.77E-03 | 3.7E-04 | 5E-05 | 0 |
| 14 | 0 | -8.05E-03 | 3.7E-04 | 3E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.076 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
