# Projection zoom lens, 16 elements, 17.07 to 22.18 mm, f/2.6

- lens: US10012815B2/example-1
- source: US10012815B2
- example: Example 1, in text.md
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
display apparatus using the same". It has 16 elements with 2 aspheric surfaces. The focal length is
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
| 1 | 17.07 | 2.6 | 38.3 | 11.766 | 4.473 | 69.726 | 4.096 | 14.458 | 11.941 | 2 | 3.351 | 2.078 | 1534 |
| 2 | not given | 2.6 | not given | 11.766 | 4.473 | 52.162 | 10.012 | 21.25 | 7.578 | 2 | 4.287 | 10.362 | 1534 |
| 3 | 22.18 | 2.6 | 31.3 | 11.766 | 4.473 | 34.853 | 18.45 | 26.982 | 1.5 | 4.855 | 4.092 | 16.92 | 1534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.8794 | 4.35 | 1.51633 / 64.14 | asphere |
| 2 | 79.985 | 15 | air |  |
| 3 | 66.8497 | 2.6 | 1.713 / 53.87 | asphere |
| 4 | 27.5965 | 15.7 | air |  |
| 5 | -52.8286 | 2 | 1.497 / 81.54 |  |
| 6 | 50.8683 | d6 | air |  |
| 7 | -122.217 | 2 | 1.744 / 44.79 |  |
| 8 | 243.6367 | d8 | air |  |
| 9 | 100.5865 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 58.3826 | 11.2 | 1.673 / 38.15 |  |
| 11 | -53.5108 | d11 | air |  |
| 12 | 72.7271 | 3.3 | 1.58913 / 61.13 |  |
| 13 | 140.7457 | d13 | air |  |
| 14 | 76.0349 | 3.6 | 1.80518 / 25.46 |  |
| 15 | 1029.7681 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 450.5117 | 3.7 | 1.51633 / 64.14 |  |
| 18 | -40.2807 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -68.5657 | d19 | air |  |
| 20 | -352.9245 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 28.6885 | 5.9 | 1.51633 / 64.14 |  |
| 22 | -48.2408 | d22 | air |  |
| 23 | -26.0376 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 77.5206 | 5.75 | 1.51633 / 64.14 |  |
| 25 | -48.123 | 1.16 | air |  |
| 26 | 267.1779 | 8.75 | 1.497 / 81.54 |  |
| 27 | -30.1637 | d27 | air |  |
| 28 | 89.1406 | 5 | 1.80809 / 22.76 |  |
| 29 | -223.9052 | 5 | air |  |
| 30 | infinity | 37 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 4 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.96 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.2232E-06 | -1.252E-09 | 7.7393E-13 | -2.6304E-16 | 5.868E-20 |
| 3 | 0 | -3.0924E-06 | 9.544E-10 | 9.433E-13 | -1.7525E-15 | 8.9021E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.07 | mm | 0.0683 | printed | Table 1 |
| f_3 | focal length | position 3 | 22.18 | mm | 0.0887 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field, F-number: the patent prints one F-number, 2.6, and an image circle of 27.08 for all
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
