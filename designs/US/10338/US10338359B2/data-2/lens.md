# Zoom lens, 14 elements, 3.83 to 168.13 mm, f/1.73 to 5.14

- lens: US10338359B2/data-2
- source: US10338359B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.83 to 168.13
- f_number: 1.73 to 5.14
- half_field_deg: 41 to 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.83 to 168.13 mm at
f/1.73 to 5.14, with a half field of 41 to 1.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.83 | 1.73 | 41 | 0.52 | 33.63 | 5.61 | 1.39 | 2.07 | 4.11 |
| 2 | 38.73 | 2.97 | 4.63 | 27.19 | 6.96 | 2.66 | 0.77 | 7.17 | 2.57 |
| 3 | 168.13 | 5.14 | 1.1 | 33.04 | 1.11 | 0.66 | 2.02 | 1.87 | 8.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.363 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 39.383 | 5.61 | 1.497 / 81.5 | element 2 |
| 3 | 264.287 | 0.15 | air |  |
| 4 | 42.131 | 3.48 | 1.59522 / 67.7 | element 3 |
| 5 | 184.272 | 0.1 | air |  |
| 6 | 34.209 | 2.78 | 1.59522 / 67.7 | element 4 |
| 7 | 68.015 | d7 | air |  |
| 8 | 62.33 | 0.65 | 2.001 / 29.1 | element 5 |
| 9 | 7.085 | 4.63 | air |  |
| 10 | -23.745 | 1.95 | 1.95906 / 17.5 | element 6 |
| 11 | -9.79 | 0.45 | 1.883 / 40.8 | element 7 |
| 12 | 30.14 | 0.09 | air |  |
| 13 | 15.695 | 1.2 | 1.92286 / 18.9 | element 8 |
| 14 | 35.702 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 12.672 | 5.08 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -29.444 | d17 | air | asphere |
| 18 | 10.161 | 2.58 | 1.48749 / 70.2 | element 10 |
| 19 | 105.544 | 0.5 | 2.001 / 29.1 | element 11 |
| 20 | 7.139 | 2.27 | air |  |
| 21 | 9.111 | 3.66 | 1.55332 / 71.7 | element 12, asphere |
| 22 | -12.79 | d22 | air | asphere |
| 23 | -242.373 | 0.4 | 1.91082 / 35.3 | element 13 |
| 24 | 6.669 | d24 | air |  |
| 25 | 12.126 | 2.64 | 1.60342 / 38 | element 14 |
| 26 | -14.973 | 2.68 | air |  |
| 27 | infinity | 2 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.771248 | -2.09334E-05 | -2.3203E-07 | -1.6999E-09 | -1.38448E-11 |
| 17 | 0 | 5.46054E-05 | -4.79822E-07 | 2.68075E-10 | 0 |
| 21 | -0.449533 | -9.73472E-05 | -2.95376E-06 | -5.87818E-08 | 1.57735E-09 |
| 22 | 0 | -2.91512E-06 | -4.21269E-06 | 6.53932E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.83 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 38.73 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 168.13 | mm | 0.673 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.5 | mm | 0.0841 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
