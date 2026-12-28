# Zoom lens, 13 elements, 9.06 to 35 mm, f/1.65 to 2.68

- lens: US10921569B2/data-3
- source: US10921569B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 35
- f_number: 1.65 to 2.68
- half_field_deg: 36.48 to 12.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 6 aspheric surfaces. The focal length is 9.06 to 35 mm at f/1.65 to 2.68, with a
half field of 36.48 to 12.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.65 | 36.48 | 0.4 | 12.8 | 7.86 | 4.63 | 4.3 | 4.66 |
| 2 | 17.81 | 2.3 | 23.89 | 6.43 | 5.07 | 5.41 | 6.68 | 6.11 | 9.48 |
| 3 | 35 | 2.68 | 12.7 | 13.85 | 0.6 | 5.54 | 7.06 | 12.22 | 12.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.192 | 0.7 | 1.98738 / 16.4 | element 1 |
| 2 | 22.438 | 4.4 | 1.80139 / 45.5 | element 2 |
| 3 | 357.283 | d3 | air | asphere |
| 4 | 45.306 | 0.6 | 1.85135 / 40.1 | element 3 |
| 5 | 8.785 | 4.45 | air | asphere |
| 6 | -19.311 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 63.061 | 0.05 | air |  |
| 8 | 27.583 | 1.9 | 2.00272 / 19.3 | element 5 |
| 9 | -32.364 | 0.85 | air |  |
| 10 | -13.705 | 0.4 | 1.804 / 46.6 | element 6 |
| 11 | -55.531 | d11 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 17.673 | 3.1 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -35.987 | 0.05 | air | asphere |
| 15 | 16.538 | 2.45 | 1.7725 / 49.6 | element 8 |
| 16 | -267.485 | 0.5 | 1.85478 / 24.8 | element 9 |
| 17 | 11.747 | d17 | air |  |
| 18 | 28.26 | 2 | 1.59282 / 68.6 | element 10 |
| 19 | -62.418 | d19 | air |  |
| 20 | 241.562 | 1.6 | 1.59201 / 67 | element 11 |
| 21 | -39.107 | d21 | air | asphere |
| 22 | -60.711 | 0.55 | 1.89286 / 20.4 | element 12 |
| 23 | 61.094 | 0.05 | air |  |
| 24 | 15.973 | 2.2 | 1.76802 / 49.2 | element 13, asphere |
| 25 | 42.476 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.4841E-07 | 4.26662E-09 | -8.01526E-12 |
| 5 | 0 | -1.27466E-05 | -2.09736E-07 | -2.72685E-09 |
| 13 | 0 | -3.00819E-05 | -1.35667E-07 | 2.21571E-09 |
| 14 | 0 | 3.77114E-05 | -2.02472E-07 | 2.36473E-09 |
| 21 | 0 | 1.4799E-05 | 1.90732E-07 | -3.40402E-10 |
| 24 | 0 | -5.1265E-05 | 1.93088E-07 | -9.34658E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.81 | mm | 0.0712 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.02 | mm | 0.0441 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.74 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
