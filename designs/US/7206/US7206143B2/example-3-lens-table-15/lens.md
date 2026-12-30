# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-3-lens-table-15
- source: US7206143B2
- example: Example 3 lens table 15, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 3.419 | 0.8507 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -6.3823 | 0.321 | air | asphere |
| 4 | -9.4028 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 5.4033 | 0.4938 | air |  |
| 6 | -4.6192 | 0.9402 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.3567 | 0.2 | air | asphere |
| 8 | 1.7397 | 0.9358 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4412 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.3085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.4451 | -0.010037 | 0.0074001 | -0.0073135 |  |
| 3 | 0 | -0.0042131 | 0.0034938 | 0.0013127 |  |
| 4 | 28.7894 | -0.0069309 | 0.018015 | -0.00075585 |  |
| 6 | -61.1869 | 0.030584 | -0.0090943 | 0.0013737 |  |
| 7 | -4.7251 | -0.0060839 | 0.00044494 | 0.0015774 |  |
| 8 | -2.7375 | -0.017588 | -0.0014478 | 0.00074705 | -4.888e-05 |
| 9 | -2.7344 | -0.016642 | 0.00042423 | 7.9273e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 3 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
