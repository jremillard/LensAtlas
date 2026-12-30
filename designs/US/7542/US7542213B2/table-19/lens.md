# Zoom projection lens, 12 elements, 1 mm

- lens: US7542213B2/table-19
- source: US7542213B2
- example: Table 19, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projecting zoom lens and projection
display device". It has 12 elements and 4 aspheric surfaces. The focal length is 1 mm, with a half
field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4957 | 0.182 | 1.713 / 53.9 | element 1 |
| 2 | 1.0952 | 0.4774 | air |  |
| 3 | -3.8819 | 0.0936 | 1.51633 / 64.1 | element 2 |
| 4 | 3.1649 | 0.0104 | air |  |
| 5 | 2.2711 | 0.1559 | 1.51007 / 56.2 | element 3, asphere |
| 6 | 1.5854 | 0.9492 | air | asphere |
| 7 | 2.8617 | 0.2953 | 1.834 / 37.2 | element 4 |
| 8 | -6.8726 | 0.5191 | air |  |
| 9 | 2.0155 | 0.3349 | 1.801 / 35 | element 5 |
| 10 | -1.9491 | 0.078 | 1.84666 / 23.8 | element 6 |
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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -0.0039 | -2.3694E-02 | 5.9007E-02 | -5.278E-02 | -5.7817E-02 | 6.2859E-02 | 7.496E-05 |
| 6 | -0.5801 | -8.8695E-02 | 8.5342E-02 | -1.0288E-01 | -5.2627E-02 | 1.3814E-01 | -5.7287E-02 |
| 14 | 0 | -7.5105E-01 | 1.5202E+00 | -4.5495E+00 | 7.7522E+00 | 0 | 0 |
| 15 | 0 | -6.2422E-01 | 1.4641E+00 | -3.6696E+00 | 4.4768E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
