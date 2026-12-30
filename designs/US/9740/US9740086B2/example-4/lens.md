# Projection zoom lens, 17 elements, 36.88 to 44.99 mm, f/2.28 to 2.53

- lens: US9740086B2/example-4
- source: US9740086B2
- example: Example 4, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.88 to 44.99
- f_number: 2.28 to 2.53
- half_field_deg: 41 to 35.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Wide field angle projection system and
projection-type image display apparatus". It has 17 elements with 2 aspheric surfaces. The focal
length is 36.88 to 44.99 mm at f/2.28 to 2.53, with a half field of 41 to 35.6 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d17 | d27 | d33 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.88 | 2.28 | 41 | 12.41 | 62.12 | 68.8 | 5.79 | 0.8 | 17.41 | 3800 |
| 2 | 44.99 | 2.53 | 35.6 | 12.41 | 23.86 | 74.32 | 15.89 | 10.14 | 30.71 | 3800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.288 | 10.321 | 1.51633 / 64.1 |  |
| 2 | 784.171 | 0.3 | air |  |
| 3 | 105.87 | 5 | 1.53116 / 56.0 | asphere |
| 4 | 70.725 | d4 | air | asphere |
| 5 | 89.839 | 4 | 1.80518 / 25.46 |  |
| 6 | 47.932 | 20.35 | air |  |
| 7 | 206.978 | 3.5 | 1.62299 / 58.12 |  |
| 8 | 66.313 | 21.122 | air |  |
| 9 | -81.016 | 5 | 1.497 / 81.54 |  |
| 10 | 190.501 | 17.425 | air |  |
| 11 | 211.197 | 18.846 | 1.59551 / 39.22 |  |
| 12 | -107.12 | d12 | air |  |
| 13 | 113.357 | 4.985 | 1.84666 / 23.78 |  |
| 14 | 187.335 | d14 | air |  |
| 15 | infinity | 5 | air | stop |
| 16 | 92.384 | 3.844 | 1.48749 / 70.23 |  |
| 17 | 187.44 | d17 | air |  |
| 18 | -169.646 | 6.412 | 1.48749 / 70.23 |  |
| 19 | -60.995 | 2.293 | air |  |
| 20 | -56.482 | 2.6 | 1.8061 / 33.27 |  |
| 21 | 161.785 | 1.67 | air |  |
| 22 | 132.347 | 11.863 | 1.8061 / 33.27 |  |
| 23 | -99.21 | 23.14 | air |  |
| 24 | 171.455 | 15.592 | 1.497 / 81.54 |  |
| 25 | -63.49 | 2.198 | air |  |
| 26 | -58.089 | 2 | 1.8061 / 33.27 |  |
| 27 | -134.958 | d27 | air |  |
| 28 | 332.428 | 13.473 | 1.48749 / 70.23 |  |
| 29 | -72.47 | 0.2 | air |  |
| 30 | -82.011 | 2.8 | 1.8061 / 33.27 |  |
| 31 | 85.82 | 1.789 | air |  |
| 32 | 93.62 | 13.09 | 1.497 / 81.54 |  |
| 33 | -225.21 | d33 | air |  |
| 34 | 148.929 | 10.391 | 1.84666 / 23.78 |  |
| 35 | -406.462 | 10 | air |  |
| 36 | infinity | 66 | 1.5168 / 64.2 | plane plate |
| 37 | infinity | 23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.359 | 4.31358E-07 | -5.25336E-11 | -3.1548E-15 | -5.85567E-19 | 1.67212E-22 | -8.08883E-26 | 7.51322E-30 |
| 4 | -0.436 | 3.75384E-07 | -1.02383E-10 | 2.70128E-14 | -3.13601E-17 | 8.61565E-21 | -1.31064E-24 | 9.94791E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.88 | mm | 0.148 | printed | Table 13 |
| f_2 | focal length | position 2 | 44.99 | mm | 0.18 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
