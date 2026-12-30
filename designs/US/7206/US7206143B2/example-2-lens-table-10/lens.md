# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-2-lens-table-10
- source: US7206143B2
- example: Example 2 lens table 10, in text.md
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
| 2 | 4.4565 | 1.1 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -2.1704 | 0.2 | air |  |
| 4 | -2.8359 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 6.3875 | 0.4007 | air |  |
| 6 | -7.2815 | 0.85 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.9376 | 0.2993 | air | asphere |
| 8 | 1.7581 | 1 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4377 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.1999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.0288 | -0.023412 | -0.0008407 | -0.012429 |  |
| 4 | -1.3326 | 0.0037822 | 0.023627 | -0.0029461 |  |
| 6 | -227.822 | 0.027845 | -0.010049 | 0.0021183 |  |
| 7 | -4.2976 | -9.5415e-05 | 0.0027085 | 0.0015866 |  |
| 8 | -3.7754 | -0.013483 | -0.0010994 | 0.00072599 | -5.3732e-05 |
| 9 | -2.8435 | -0.013715 | 0.00092815 | 2.419e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 2 lens table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
