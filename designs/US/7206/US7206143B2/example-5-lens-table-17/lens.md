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
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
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
| 1 | -41.1635 | -0.028462 | -0.0077157 | 0.0015796 |  |
| 4 | 0 | 0.010483 | 0.026665 | -0.01541 |  |
| 6 | -321.8313 | 0.031497 | -0.010491 | 0.001591 |  |
| 7 | -1.2899 | -0.0034629 | 0.0070928 | -0.0015552 |  |
| 8 | -4.0442 | -0.0042765 | -0.0011868 | 0.00058476 | -4.3388e-05 |
| 9 | -2.6411 | -0.014001 | 0.0012787 | 6.41e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 5 lens table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
