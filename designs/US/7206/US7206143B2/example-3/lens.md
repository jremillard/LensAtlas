# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-3
- source: US7206143B2
- example: Example 3, in text.md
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
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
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
| 2 | 2.958 | 0.9782 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -3.7349 | 0.2 | air |  |
| 4 | -4.5007 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 4.2505 | 0.5088 | air |  |
| 6 | -4.9834 | 0.992 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.3461 | 0.2 | air | asphere |
| 8 | 1.8807 | 0.971 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.5744 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0122 | -0.0079574 | 0.002572 | -0.0039381 |  |
| 4 | 2.3582 | -0.004711 | 0.011238 | -0.00012909 |  |
| 6 | -58.624 | 0.026841 | -0.0088928 | 0.0013969 |  |
| 7 | -4.7253 | -0.0076461 | -0.001213 | 0.001534 |  |
| 8 | -2.1946 | -0.018009 | -0.0017068 | 0.00070113 | -4.1845e-05 |
| 9 | -2.5566 | -0.015481 | -0.00021682 | 0.0001178 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
