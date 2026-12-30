# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-3-lens-table-11
- source: US7206143B2
- example: Example 3 lens table 11, in text.md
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
| 2 | 6.058 | 1.5603 | 1.51633 / 64.14 | element 1, asphere |
| 3 | -1.8365 | 0.5244 | air |  |
| 4 | -1.8113 | 0.6 | 1.6727 / 32.1 | element 2, asphere |
| 5 | 60.9001 | 0.3011 | air |  |
| 6 | -3.4702 | 1.2135 | 1.65844 / 50.88 | element 3, asphere |
| 7 | -2.0141 | 0.2 | air | asphere |
| 8 | 1.9471 | 1 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6329 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.3681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -13.3576 | -0.019824 | -0.0057656 | -0.0075488 |  |
| 4 | 0.1911 | -0.0096408 | 0.019505 | 0.0027521 |  |
| 6 | -24.7942 | 0.015258 | -0.0016199 | 0.00054007 |  |
| 7 | -1.5005 | 0.0022962 | -0.0020233 | 0.0013299 |  |
| 8 | -2.6822 | -0.01474 | -0.00052372 | 0.00032137 | -1.6414e-05 |
| 9 | -3.1089 | -0.013381 | -0.00030394 | 0.00010577 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 3 lens table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
