# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-6-lens-table-18
- source: US7206143B2
- example: Example 6 lens table 18, in text.md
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
| 2 | 3.8968 | 0.9226 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -3.9948 | 0.2 | air |  |
| 4 | 43.0601 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.6728 | 0.6191 | air |  |
| 6 | -5.8315 | 1.0602 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.6881 | 0.2 | air | asphere |
| 8 | 1.583 | 0.8481 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.331 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.9371 | -0.014317 | -0.0013226 | -0.002364 |  |
| 4 | 0 | -0.0023264 | 0.012597 | -0.0018873 |  |
| 6 | -100.4964 | 0.039089 | -0.0085671 | 0.0010117 |  |
| 7 | -3.409 | 0.00033244 | 0.0018051 | 4.5537e-06 |  |
| 8 | -3.0523 | -0.0075482 | -0.0029533 | 0.0006836 | -3.5377e-05 |
| 9 | -2.5972 | -0.013548 | 3.9581e-05 | 8.7152e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 6 lens table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
