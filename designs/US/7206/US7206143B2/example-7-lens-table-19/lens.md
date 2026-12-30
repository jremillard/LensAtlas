# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-7-lens-table-19
- source: US7206143B2
- example: Example 7 lens table 19, in text.md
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
imaging system incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length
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
| 2 | 4.2226 | 0.8904 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -3.7513 | 0.2 | air | asphere |
| 4 | 32.1671 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.0997 | 0.3982 | air | asphere |
| 6 | 143.1654 | 1.0976 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -3.1397 | 0.4638 | air | asphere |
| 8 | 1.6585 | 0.8 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.3917 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2181 | -0.012931 | 0.0097714 | -0.012065 |  |
| 3 | 0 | 0.013343 | 0.0069215 | -0.0085398 |  |
| 4 | 0 | -0.025854 | 0.0079194 | 0.0017619 |  |
| 5 | 0 | -0.032749 | -0.014779 | 0.0046729 |  |
| 6 | 0 | 0.080638 | -0.02514 | 0.002647 |  |
| 7 | -0.3492 | -0.002687 | 0.018093 | -0.0026323 |  |
| 8 | -3.5008 | -0.016963 | -0.0039215 | 0.0013806 | -9.3729e-05 |
| 9 | -2.2807 | -0.03286 | 0.002748 | -1.8399e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 7 lens table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
