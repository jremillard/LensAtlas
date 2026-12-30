# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-1-lens-table-15
- source: US7301712B2
- example: Example 1 lens table 15, in text.md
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
| 2 | -6.6854 | 1.3215 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7303 | 0.1459 | air | asphere |
| 4 | -30.012 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.7826 | 0.6381 | air | asphere |
| 6 | 3.0717 | 1.1734 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -3.9927 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.2812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -27.8001 | -0.17921 | 0.28337 | -1.0853 | 0.89415 |
| 3 | -2.9582 | -0.1412 | 0.0027136 | -0.0038084 | -0.014846 |
| 4 | 0 | 0.033297 | -0.034902 | 0.018527 | -0.0020576 |
| 5 | -4.8798 | -0.018292 | 0.040871 | -0.02415 | 0.005424 |
| 6 | 0 | -0.071823 | 0.026857 | -0.0041832 | -0.00045583 |
| 7 | -35.0647 | -0.043006 | 0.016318 | -0.001538 | -0.00041595 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 1 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
