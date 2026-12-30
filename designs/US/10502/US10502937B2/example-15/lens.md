# Zoom lens, 14 elements, 4.25 to 62.41 mm

- lens: US10502937B2/example-15
- source: US10502937B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 62.41
- f_number: not given
- half_field_deg: 41.95 to 3.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 14 elements and 8 aspheric surfaces. The focal length is
4.25 to 62.41 mm, with a half field of 41.95 to 3.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.25 | not given | 41.955 | 0.6 | 41.65 | 12.89 | 2.33 | 6.78 |
| 2 | 16.28 | not given | 12 | 23.92 | 18.33 | 3.4 | 6.23 | 12.37 |
| 3 | 62.41 | not given | 3.205 | 40.98 | 1.27 | 1.2 | 11.51 | 9.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.305 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 39.739 | 9.8 | 1.51633 / 64.14 | element 2 |
| 3 | 510.162 | 0.25 | air |  |
| 4 | 43.101 | 6.7 | 1.72916 / 54.68 | element 3 |
| 5 | 279.799 | d5 | air |  |
| 6 | 292.375 | 1 | 1.8515 / 40.78 | element 4 |
| 7 | 10.139 | 6.5 | air |  |
| 8 | -35.627 | 0.8 | 1.63493 / 23.9 | element 5, asphere |
| 9 | 24.038 | 2.79 | air | asphere |
| 10 | -50.917 | 1 | 1.58313 / 59.38 | element 6 |
| 11 | 23.297 | 4 | 2.00069 / 25.46 | element 7 |
| 12 | -54.268 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 16.043 | 5.7 | 1.8322 / 40.1 | element 8, asphere |
| 15 | -120.926 | 1.87 | air | asphere |
| 16 | 25.968 | 1 | 1.85478 / 24.8 | element 9 |
| 17 | 8.834 | 4.4 | 1.43875 / 94.66 | element 10 |
| 18 | -37.9 | d18 | air |  |
| 19 | -25.596 | 1 | 1.53071 / 55.69 | element 11, asphere |
| 20 | 14.29 | d20 | air | asphere |
| 21 | 13.514 | 4.3 | 1.53071 / 55.69 | element 12, asphere |
| 22 | -44.164 | 0.45 | air | asphere |
| 23 | 66.275 | 1 | 1.85478 / 24.8 | element 13 |
| 24 | 9.67 | 5 | 1.7725 / 49.6 | element 14 |
| 25 | -26.17 | 1.9 | air |  |
| 26 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 7.00154E-05 | -9.56717E-07 | 2.23446E-08 | -2.19934E-10 | 5.58216E-13 |
| 9 | 0 | 2.03014E-05 | -1.73413E-06 | 4.54113E-08 | -5.93032E-10 | 2.50946E-12 |
| 14 | 0 | -1.4278E-05 | 1.4891E-08 | 0 | 0 | 0 |
| 15 | 0 | 3.2134E-05 | 1.87989E-08 | 0 | 0 | 0 |
| 19 | 0 | 8.28574E-05 | -6.70538E-07 | 0 | 0 | 0 |
| 20 | 0 | 2.72604E-05 | -6.70538E-07 | 0 | 0 | 0 |
| 21 | 0 | 3.43371E-05 | -6.70538E-07 | 0 | 0 | 0 |
| 22 | 0 | 2.10868E-04 | -1.28308E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 16.28 | mm | 0.0651 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 62.41 | mm | 0.25 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
