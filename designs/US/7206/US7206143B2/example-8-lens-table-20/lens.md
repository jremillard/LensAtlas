# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-8-lens-table-20
- source: US7206143B2
- example: Example 8 lens table 20, in text.md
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
| 2 | 8.3641 | 1.283 | 1.51291 / 67.78 | element 1, asphere |
| 3 | -2.2018 | 0.6575 | air | asphere |
| 4 | -1.9227 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | -12.2576 | 0.3774 | air | asphere |
| 6 | -2.4809 | 0.9537 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.7016 | 0.2 | air | asphere |
| 8 | 1.7817 | 0.9584 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.5158 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -45.2051 | -0.023064 | -0.0083597 | -0.006078 |  |
| 3 | 0 | -0.023436 | 0.0012593 | -0.00032496 |  |
| 4 | 0.2908 | -0.015249 | 0.023548 | 0.0022143 |  |
| 5 | 0 | 0.0068533 | -0.0033852 | -0.0014124 |  |
| 6 | -14.2402 | 0.013445 | -0.0024238 | -0.0013253 |  |
| 7 | -1.5908 | 0.0021994 | -0.0023496 | 0.0015856 |  |
| 8 | -3.1048 | -0.012865 | -0.0014132 | 0.00044014 | -2.1379e-05 |
| 9 | -3.2141 | -0.014652 | -0.00028983 | 0.00010829 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 8 lens table 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
