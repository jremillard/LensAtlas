# Zoom projection lens, 12 elements, 1 mm

- lens: US7542213B2/table-19
- source: US7542213B2
- example: Table 19, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projecting zoom lens and projection
display device". It has 12 elements and 12 aspheric surfaces. The focal length is 1 mm.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4957 | 0.182 | 1.713 / 53.9 | element 1, asphere |
| 2 | 1.0952 | 0.4774 | air | asphere |
| 3 | -3.8819 | 0.0936 | 1.51633 / 64.1 | element 2, asphere |
| 4 | 3.1649 | 0.0104 | air | asphere |
| 5 | 2.2711 | 0.1559 | 1.51007 / 56.2 | element 3, asphere |
| 6 | 1.5854 | 0.9492 | air | asphere |
| 7 | 2.8617 | 0.2953 | 1.834 / 37.2 | element 4, asphere |
| 8 | -6.8726 | 0.5191 | air | asphere |
| 9 | 2.0155 | 0.3349 | 1.801 / 35 | element 5, asphere |
| 10 | -1.9491 | 0.078 | 1.84666 / 23.8 | element 6, asphere |
| 11 | 4.4562 | 0.8837 | air |  |
| 12 | 1.8522 | 0.1743 | 1.6398 / 34.5 | element 7 |
| 13 | -12.2936 | 0.0517 | air |  |
| 14 | 5.5962 | 0.078 | 1.80518 / 25.4 | element 8, asphere |
| 15 | 1.0919 | 0.1984 | air | asphere |
| 16 | -0.8811 | 0.0624 | 1.7495 / 35.3 | element 9 |
| 17 | 2.9919 | 0.3141 | 1.497 / 81.5 | element 10 |
| 18 | -1.2026 | 0.0104 | air |  |
| 19 | 32.0898 | 0.3297 | 1.72916 / 54.7 | element 11 |
| 20 | -1.3474 | 0.0259 | air |  |
| 21 | 5.4022 | 0.2266 | 1.713 / 53.9 | element 12 |
| 22 | -3.6661 | 0.3451 | air |  |
| 23 | infinity | 1.5462 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.001682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 1.47E+00 | 2.67E+00 | 7.6E-01 | 5.1E-01 | 1.01E+02 |
| 2 | 0 | 0 | 0 | 1.38E+00 | 2.92E+00 | 5.7E-01 | 9.2E-01 | 1.01E+02 |
| 3 | 0 | 0 | 0 | 1.4E+00 | 1.95E+00 | 7.9E-01 | 3.8E-01 | 1.01E+02 |
| 4 | 0 | 0 | 0 | 1.47E+00 | 3.07E+00 | 7.1E-01 | 8.2E-01 | 1.01E+02 |
| 5 | 0.9961 | -2.3694E-02 | 5.9007E-02 | -5.278E-02 | 0 | -5.7817E-02 | 0 | 6.2859E-02 |
| 6 | 0.4199 | -8.8695E-02 | 8.5342E-02 | -1.0288E-01 | 0 | -5.2627E-02 | 0 | 1.3814E-01 |
| 7 | 0 | 0 | 0 | 1.32E+00 | 1.36E+00 | 5.8E-01 | 3.4E-01 | 1.01E+02 |
| 8 | 0 | 0 | 0 | 1.32E+00 | 1.47E+00 | 6E-01 | 4E-01 | 1.01E+02 |
| 9 | 0 | 0 | 0 | 1.32E+00 | 1.42E+00 | 6.3E-01 | 3.5E-01 | 1.01E+02 |
| 10 | 0 | 0 | 0 | 1.36E+00 | 1.68E+00 | 7.3E-01 | 6.8E-01 | 1.07E+02 |
| 14 | 1 | -7.5105E-01 | 1.5202E+00 | -4.5495E+00 | 0 | 7.7522E+00 | 0 | 0 |
| 15 | 1 | -6.2422E-01 | 1.4641E+00 | -3.6696E+00 | 0 | 4.4768E+00 | 0 | 0 |

| surface | A13 | A14 |
|---|---|---|
| 1 | 3.73E+00 | 5.96E+01 |
| 2 | 6.58E+00 | 7.5E+01 |
| 3 | 6.18E+00 | 5.98E+01 |
| 4 | 6.31E+00 | 6.86E+01 |
| 5 | 0 | 7.496E-05 |
| 6 | 0 | -5.7287E-02 |
| 7 | 3.32E+00 | 6.04E+01 |
| 8 | 3.33E+00 | 6.02E+01 |
| 9 | 3.78E+00 | 6E+01 |
| 10 | 5.45E+00 | 6E+01 |
| 14 | 0 | 0 |
| 15 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
