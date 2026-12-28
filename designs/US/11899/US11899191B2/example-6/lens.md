# Zoom lens, 22 elements, 45 to 129.6 mm, f/2.25

- lens: US11899191B2/example-6
- source: US11899191B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45 to 129.6
- f_number: 2.25
- half_field_deg: 25.68 to 9.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements and 2 aspheric surfaces. The focal length is 45 to 129.6 mm at f/2.25, with a half field
of 25.68 to 9.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 45 | 2.25 | 25.68 | 1 | 24.97 | 14.15 | 19.4 |
| 2 | 103.95 | 2.24 | 11.76 | 43.38 | 4.24 | 7.48 | 4.43 |
| 3 | 129.6 | 2.25 | 9.48 | 51.17 | 4.86 | 1.99 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4029.834 | 5.15 | 1.51633 / 64.1 | element 1 |
| 2 | -385.01 | 0.2 | air |  |
| 3 | 1020.499 | 3 | 1.6516 / 58.5 | element 2 |
| 4 | 128.034 | 30.08 | air |  |
| 5 | -132.222 | 2.4 | 1.6134 / 44.3 | element 3 |
| 6 | 101.91 | 5.59 | 1.84666 / 23.8 | element 4 |
| 7 | 240.074 | 2.45 | air |  |
| 8 | 430.739 | 6.94 | 1.60311 / 60.6 | element 5, asphere |
| 9 | -170.604 | 0.3 | air |  |
| 10 | 167.508 | 2.5 | 1.84666 / 23.8 | element 6 |
| 11 | 82.157 | 13.08 | 1.43875 / 94.9 | element 7 |
| 12 | -155.312 | 0.2 | air |  |
| 13 | 76.756 | 8.95 | 1.703 / 52.4 | element 8 |
| 14 | 547.699 | d14 | air |  |
| 15 | 148.74 | 1.5 | 1.59522 / 67.7 | element 9 |
| 16 | 32.787 | 8.13 | air |  |
| 17 | -163.643 | 1.5 | 1.57099 / 50.8 | element 10 |
| 18 | 37.352 | 5.54 | 2.001 / 29.1 | element 11 |
| 19 | 218.366 | 3.37 | air |  |
| 20 | -79.877 | 1.5 | 1.90525 / 35 | element 12 |
| 21 | -402.317 | d21 | air |  |
| 22 | -66.39 | 1.5 | 1.59522 / 67.7 | element 13 |
| 23 | 398.462 | d23 | air |  |
| 24 | infinity | 1.31 | air | stop |
| 25 | 86.32 | 4.97 | 1.883 / 40.8 | element 14 |
| 26 | -205.716 | d26 | air | asphere |
| 27 | 50.692 | 10.51 | 1.5941 / 60.5 | element 15 |
| 28 | -53.238 | 1.5 | 1.77047 / 29.7 | element 16 |
| 29 | 48.329 | 9.44 | air |  |
| 30 | 64.623 | 6.2 | 2.0509 / 26.9 | element 17 |
| 31 | -217.688 | 0.2 | air |  |
| 32 | 65.531 | 1.1 | 1.85478 / 24.8 | element 18 |
| 33 | 28.153 | 10.56 | 1.43875 / 94.7 | element 19 |
| 34 | -214.93 | 0.2 | air |  |
| 35 | 97.225 | 5.81 | 1.89286 / 20.4 | element 20 |
| 36 | -109.967 | 1.1 | 1.95375 / 32.3 | element 21 |
| 37 | 34.58 | 3.65 | air |  |
| 38 | 37.676 | 6.98 | 1.51633 / 64.1 | element 22 |
| 39 | 744.601 | 62.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.31283E-08 | 3.95673E-12 | -1.09447E-15 |
| 26 | 0 | 1.21365E-06 | -2.16657E-11 | -2.45189E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 62.06 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 103.95 | mm | 0.416 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.06 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 129.6 | mm | 0.518 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.06 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
