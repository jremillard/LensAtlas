# Zoom lens, 12 elements, 7.01 to 65.9 mm, f/3.1 to 5.22

- lens: US8149515B2/example-1
- source: US8149515B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.01 to 65.9
- f_number: 3.1 to 5.22
- half_field_deg: 28.9 to 3.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 7.01 to 65.9 mm at f/3.1 to
5.22, with a half field of 28.9 to 3.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.01 | 3.1 | 28.9 | 0.6 | 11.73 | 16.87 | 6.21 | 5.17 |
| 2 | 35.82 | 4.3 | 6.18 | 9.94 | 2.39 | 4.31 | 15.74 | 8.15 |
| 3 | 65.9 | 5.22 | 3.37 | 12.01 | 0.31 | 1.8 | 23.92 | 2.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.491 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 21.92 | 4.28 | 1.59201 / 67 | element 2 |
| 3 | -428.082 | 0.05 | air |  |
| 4 | 21.101 | 2.89 | 1.7725 / 49.6 | element 3 |
| 5 | 94.188 | d5 | air |  |
| 6 | 106.997 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 8.765 | 3.41 | air |  |
| 8 | -17.734 | 0.55 | 1.816 / 46.6 | element 5 |
| 9 | 19.9 | 0.12 | air |  |
| 10 | 15.052 | 1.9 | 2.14352 / 17.8 | element 6, asphere |
| 11 | 70 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.353 | 3.1 | 1.58913 / 61.1 | element 7, asphere |
| 15 | -31.175 | 0.24 | air |  |
| 16 | -59.294 | 0.7 | 1.7495 / 35.3 | element 8 |
| 17 | 11.945 | 1.67 | air |  |
| 18 | infinity | 4 | air | stop |
| 19 | 10.412 | 3.58 | 1.497 / 81.6 | element 9, asphere |
| 20 | -43.813 | 1.76 | air |  |
| 21 | -7.05 | 0.7 | 1.713 / 53.9 | element 10 |
| 22 | -14.153 | d22 | air |  |
| 23 | 19.732 | 3.25 | 1.6935 / 53.2 | element 11, asphere |
| 24 | -30.172 | 0.6 | 1.84666 / 23.8 | element 12 |
| 25 | -152.579 | d25 | air |  |
| 26 | infinity | 0.31 | 1.54427 / 70.6 |  |
| 27 | infinity | 0.5 | 1.494 / 75 |  |
| 28 | infinity | 0.4 | air |  |
| 29 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 30 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.530134 | -1.20991E-05 | 4.32018E-08 | -1.23062E-08 | 1.6131E-10 |
| 14 | -0.335905 | -4.82963E-05 | -6.54168E-07 | -9.30211E-09 | 0 |
| 19 | -0.33088 | -4.79598E-05 | 2.84402E-06 | -1.29374E-07 | 4.9675E-09 |
| 23 | -0.134241 | 1.69409E-06 | 7.75735E-07 | -2.20352E-08 | 3.1521E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.01 | mm | 0.028 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.12 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.82 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.12 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 65.9 | mm | 0.264 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.12 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_1` (calculated 0.127079): printed back focus 0.12 for all positions; the
  rounded table gives 0.127.
