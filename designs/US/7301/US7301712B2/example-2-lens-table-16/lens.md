# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2-lens-table-16
- source: US7301712B2
- example: Example 2 lens table 16, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -11.2515 | 1.0585 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7488 | 0.1029 | air | asphere |
| 4 | -10.6642 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8605 | 0.6195 | air | asphere |
| 6 | 4.8797 | 1.1406 | 1.6516 / 58.5 | element 3, asphere |
| 7 | -3.7876 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.0583 | -0.1983 | 0.18892 | -0.99116 | 0.79724 |
| 3 | -3.0167 | -0.18704 | -0.030791 | 0.084573 | -0.09181 |
| 4 | 0 | -0.022863 | 0.053472 | 0.0021013 | -0.011119 |
| 5 | -5.5091 | -0.0056563 | 0.033297 | -0.0068881 | -0.001794 |
| 6 | 0 | -0.04485 | 0.025395 | -0.0074272 | 0.00067279 |
| 7 | -21.8659 | -0.032435 | 0.013768 | -0.0024795 | -8.244e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 2 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
