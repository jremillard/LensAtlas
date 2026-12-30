# Projection zoom lens, 16 elements, 17.07 to 25.6 mm, f/2.6

- lens: US10139606B2/example-3
- source: US10139606B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.07 to 25.6
- f_number: 2.6
- half_field_deg: 38.29 to 27.79
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens for forming high-definition image and
image projection apparatus having the same". It has 16 elements with 2 aspheric surfaces. The focal
length is 17.07 to 25.6 mm at f/2.6, with a half field of 38.29 to 27.79 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d11 | d13 | d15 | d16 | d19 | d22 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.07 | 2.6 | 38.29 | 86.686 | 1 | 2.276 | 17.353 | 2 | 3.72 | 1.736 | 1534 |
| 2 | not given | 2.6 | not given | 57.331 | 13.211 | 10.662 | 11.766 | 2 | 4.869 | 14.932 | 1534 |
| 3 | 25.6 | 2.6 | 27.79 | 28.833 | 29.832 | 17.562 | 1.158 | 8.831 | 4.069 | 24.487 | 1534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.037 | 5.2 | 1.6516 / 58.55 | asphere |
| 2 | 81.317 | 11.37 | air |  |
| 3 | 78.755 | 2.6 | 1.717 / 47.93 | asphere |
| 4 | 26.479 | 14.88 | air |  |
| 5 | -49.105 | 2 | 1.497 / 81.54 |  |
| 6 | 68.511 | 6.26 | air |  |
| 7 | -98.771 | 2 | 1.744 / 44.79 |  |
| 8 | 216.288 | 3.78 | air |  |
| 9 | 106.384 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 55.801 | 12 | 1.72047 / 34.71 |  |
| 11 | -50.18 | d11 | air |  |
| 12 | 77.044 | 3.27 | 1.57099 / 50.80 |  |
| 13 | 148.87 | d13 | air |  |
| 14 | 58.136 | 4.69 | 1.69895 / 30.13 |  |
| 15 | -929.556 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -509.441 | 4.18 | 1.51633 / 64.14 |  |
| 18 | -37.43 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -62.536 | d19 | air |  |
| 20 | -272.289 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 26.043 | 6.12 | 1.51633 / 64.14 |  |
| 22 | -55.473 | d22 | air |  |
| 23 | -25.512 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 103.959 | 5.79 | 1.51633 / 64.14 |  |
| 25 | -39.92 | 1 | air |  |
| 26 | 307.279 | 8.98 | 1.497 / 81.54 |  |
| 27 | -31.148 | d27 | air |  |
| 28 | 92.899 | 5 | 1.8081 / 22.76 |  |
| 29 | -221.335 | 3.4 | air |  |
| 30 | infinity | 38.7 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 3.43 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 7.08 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.013E-06 | -8.3465E-10 | 5.6258E-13 | -1.6591E-16 | 5.9818E-20 |
| 3 | 0 | -3.8775E-06 | 4.2422E-10 | 3.4767E-12 | -4.5355E-15 | 2.0993E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.07 | mm | 0.0683 | printed | Table 3 |
| f_3 | focal length | position 3 | 25.6 | mm | 0.102 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field, F-number: the patent prints one F-number, 2.6, and an image circle of 27.08 for all
  positions.
- Surface 17 is printed with the number 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
