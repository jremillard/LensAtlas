# Projection zoom lens, 16 elements, 17.07 to 22.18 mm, f/2.6

- lens: US10012815B2/example-2
- source: US10012815B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.07 to 22.18
- f_number: 2.6
- half_field_deg: 38.3 to 31.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Projection optical system and projection type
display apparatus using the same". It has 16 elements with 3 aspheric surfaces. The focal length is
17.07 to 22.18 mm at f/2.6, with a half field of 38.3 to 31.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.6 for drawings.
- Field: image heights up to 13.54.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d13 | d15 | d16 | d19 | d22 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.07 | 2.6 | 38.3 | 12.086 | 4.402 | 70.017 | 4.662 | 13.959 | 12.125 | 2 | 3.226 | 2.962 | 1534 |
| 2 | not given | 2.6 | not given | 12.086 | 4.402 | 52.272 | 10.552 | 20.722 | 7.871 | 2 | 4.055 | 11.479 | 1534 |
| 3 | 22.18 | 2.6 | 31.3 | 12.086 | 4.402 | 33.214 | 20.951 | 26.339 | 1.5 | 5.3 | 3.408 | 18.239 | 1534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.1596 | 4.5 | 1.51633 / 64.14 | asphere |
| 2 | 83.6007 | 14 | air | asphere |
| 3 | 59.9509 | 2.6 | 1.713 / 53.87 | asphere |
| 4 | 27.8248 | 15 | air |  |
| 5 | -52.6424 | 2 | 1.497 / 81.54 |  |
| 6 | 47.3397 | d6 | air |  |
| 7 | -107.4611 | 2 | 1.744 / 44.79 |  |
| 8 | 204.022 | d8 | air |  |
| 9 | 98.0378 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 56.2035 | 11.2 | 1.673 / 38.15 |  |
| 11 | -51.832 | d11 | air |  |
| 12 | 73.4648 | 3.3 | 1.58913 / 61.13 |  |
| 13 | 128.667 | d13 | air |  |
| 14 | 71.7142 | 3.6 | 1.80518 / 25.46 |  |
| 15 | 1187.446 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 435.2147 | 3.7 | 1.51633 / 64.14 |  |
| 18 | -40.3754 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -66.7994 | d19 | air |  |
| 20 | -196.5375 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 29.1918 | 5.9 | 1.51633 / 64.14 |  |
| 22 | -44.7197 | d22 | air |  |
| 23 | -25.4053 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 76.0061 | 5.75 | 1.51633 / 64.14 |  |
| 25 | -44.9881 | 1.16 | air |  |
| 26 | 261.3289 | 8.75 | 1.497 / 81.54 |  |
| 27 | -29.8326 | d27 | air |  |
| 28 | 86.3781 | 5 | 1.80809 / 22.76 |  |
| 29 | -247.1264 | 5 | air |  |
| 30 | infinity | 37 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 4 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.96 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.0758E-06 | -1.3371E-09 | 7.7489E-13 | -2.6181E-16 | 5.6306E-20 |
| 2 | 0 | -4.3043E-07 | -7.5145E-11 | 4.6711E-14 | 5.4E-17 | -1.828E-20 |
| 3 | 0 | -3.2787E-06 | 5.6279E-10 | 1.4073E-12 | -1.3655E-15 | 4.3028E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.07 | mm | 0.0683 | printed | Table 2 |
| f_3 | focal length | position 3 | 22.18 | mm | 0.0887 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field, F-number: the patent prints one F-number, 2.6, and an image circle of 27.08 for all
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
