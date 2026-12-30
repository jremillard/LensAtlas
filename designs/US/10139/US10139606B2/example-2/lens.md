# Projection zoom lens, 16 elements, 13.35 to 16.69 mm, f/2.6

- lens: US10139606B2/example-2
- source: US10139606B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.35 to 16.69
- f_number: 2.6
- half_field_deg: 45.18 to 38.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens for forming high-definition image and
image projection apparatus having the same". It has 16 elements with 2 aspheric surfaces. The focal
length is 13.35 to 16.69 mm at f/2.6, with a half field of 45.18 to 38.9 degrees. The table gives 3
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
| 1 | 13.35 | 2.6 | 45.18 | 51.201 | 1.189 | 21.825 | 7.134 | 2.385 | 3.121 | 4.147 | 1225 |
| 2 | not given | 2.6 | not given | 28.463 | 14.536 | 27.726 | 3.826 | 2.328 | 3.401 | 10.722 | 1225 |
| 3 | 16.69 | 2.6 | 38.9 | 13.778 | 19.804 | 33.171 | 1.418 | 2 | 2.82 | 18.011 | 1225 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 552.855 | 4.2 | 1.6516 / 58.55 | asphere |
| 2 | 60.78 | 16 | air |  |
| 3 | 87.058 | 2.6 | 1.7725 / 49.60 | asphere |
| 4 | 27.825 | 14.82 | air |  |
| 5 | -57.297 | 2 | 1.497 / 81.54 |  |
| 6 | 62.514 | 8.49 | air |  |
| 7 | -108.109 | 2 | 1.74399 / 44.79 |  |
| 8 | 316.339 | 4.51 | air |  |
| 9 | 107.418 | 2.3 | 1.92285 / 20.88 |  |
| 10 | 56.675 | 13.8 | 1.72046 / 34.71 |  |
| 11 | -53.084 | d11 | air |  |
| 12 | 124.006 | 2.8 | 1.48749 / 70.24 |  |
| 13 | 188.554 | d13 | air |  |
| 14 | 51.517 | 4.8 | 1.69894 / 30.13 |  |
| 15 | 734.287 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 103.011 | 3.5 | 1.51633 / 64.14 |  |
| 18 | -39.886 | 1.3 | 1.90365 / 31.31 |  |
| 19 | -165.491 | d19 | air |  |
| 20 | -345.517 | 1.2 | 1.90365 / 31.31 |  |
| 21 | 25.563 | 4.9 | 1.51633 / 64.14 |  |
| 22 | -32.405 | d22 | air |  |
| 23 | -21.451 | 1.3 | 1.90365 / 31.31 |  |
| 24 | 93.198 | 4.9 | 1.51633 / 64.14 |  |
| 25 | -32.708 | 1.58 | air |  |
| 26 | 305.02 | 7 | 1.497 / 81.54 |  |
| 27 | -26.301 | d27 | air |  |
| 28 | 93.749 | 5 | 1.92285 / 20.88 |  |
| 29 | -175.752 | 3 | air |  |
| 30 | infinity | 28 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 3.43 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.08 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.0247E-06 | -3.1354E-09 | 2.2093E-12 | -8.7327E-16 | 1.7776E-19 |
| 3 | 0 | -6.2656E-06 | 4.9589E-09 | -3.3117E-12 | 2.0471E-15 | -6.0933E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.35 | mm | 0.0534 | printed | Table 2 |
| f_3 | focal length | position 3 | 16.69 | mm | 0.0668 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field, F-number: the patent prints one F-number, 2.6, and an image circle of 27.08 for all
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
