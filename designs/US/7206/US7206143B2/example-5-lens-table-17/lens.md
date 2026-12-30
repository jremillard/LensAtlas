# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-5-lens-table-17
- source: US7206143B2
- example: Example 5 lens table 17, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5817 | 0.8893 | 1.52542 / 55 | element 1, asphere |
| 2 | -2.8136 | 0.2 | air |  |
| 3 | infinity | 0.15 | air | stop |
| 4 | -514.9818 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.6847 | 0.4706 | air |  |
| 6 | -10.4467 | 0.9352 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.7241 | 0.2 | air | asphere |
| 8 | 1.8977 | 0.9071 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6446 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.4478 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -41.1635 | -2.8462E-02 | -7.7157E-03 | 1.5796E-03 | 0 |
| 4 | 0 | 1.0483E-02 | 2.6665E-02 | -1.541E-02 | 0 |
| 6 | -321.8313 | 3.1497E-02 | -1.0491E-02 | 1.591E-03 | 0 |
| 7 | -1.2899 | -3.4629E-03 | 7.0928E-03 | -1.5552E-03 | 0 |
| 8 | -4.0442 | -4.2765E-03 | -1.1868E-03 | 5.8476E-04 | -4.3388E-05 |
| 9 | -2.6411 | -1.4001E-02 | 1.2787E-03 | 6.41E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 5 lens table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
