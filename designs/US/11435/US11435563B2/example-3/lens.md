# Zoom lens, 20 elements, 24.72 to 67.89 mm, f/2.91

- lens: US11435563B2/example-3
- source: US11435563B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.89
- f_number: 2.91
- half_field_deg: 41.19 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, imaging apparatus and imaging
system having the same". It has 20 elements and 4 aspheric surfaces. The focal length is 24.72 to
67.89 mm at f/2.91, with a half field of 41.19 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d29 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 2.91 | 41.19 | 0.8 | 23.36 | 7.61 | 2.82 | 8.87 | 17.52 |
| 2 | 42.99 | 2.91 | 26.72 | 15.29 | 12.52 | 3.55 | 1.6 | 11.97 | 24.59 |
| 3 | 67.89 | 2.91 | 17.67 | 26.19 | 4.66 | 1.51 | 1.5 | 13.57 | 30.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2.1 | 1.80809 / 22.8 | element 1 |
| 2 | 79.285 | 7.12 | 1.7725 / 49.6 | element 2 |
| 3 | 418.295 | 0.15 | air |  |
| 4 | 51.172 | 6.46 | 1.72916 / 54.7 | element 3 |
| 5 | 115.687 | d5 | air |  |
| 6 | 104.876 | 1.35 | 1.883 / 40.8 | element 4 |
| 7 | 18.183 | 10.29 | air |  |
| 8 | -78.319 | 1.3 | 1.53775 / 74.7 | element 5 |
| 9 | 25.899 | 4.28 | 1.85478 / 24.8 | element 6 |
| 10 | 78.908 | 3.85 | air |  |
| 11 | 245.224 | 4.38 | 1.883 / 40.8 | element 7 |
| 12 | -43.197 | 1.35 | 1.76802 / 49.2 | element 8 |
| 13 | 182.315 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 52.693 | 2.82 | 1.883 / 40.8 | element 9 |
| 16 | 333.826 | 0.15 | air |  |
| 17 | 40.931 | 9.18 | 1.497 / 81.5 | element 10 |
| 18 | -29.811 | 1.4 | 1.95375 / 32.3 | element 11 |
| 19 | -115.074 | 1.02 | air |  |
| 20 | -202.91 | 1.9 | 1.76802 / 49.2 | element 12, asphere |
| 21 | 65 | 1.56 | 1.90366 / 31.3 | element 13 |
| 22 | 107.749 | d22 | air |  |
| 23 | 27.055 | 7.3 | 1.497 / 81.5 | element 14 |
| 24 | -86.2 | 0.15 | air |  |
| 25 | 78.034 | 3.24 | 1.59522 / 67.7 | element 15 |
| 26 | -103.467 | 0.15 | air |  |
| 27 | 84.902 | 4.37 | 1.53775 / 74.7 | element 16 |
| 28 | -38.525 | 1.45 | 1.854 / 40.4 | element 17 |
| 29 | -1848.701 | d29 | air | asphere |
| 30 | 37.828 | 0.88 | 1.95375 / 32.3 | element 18, asphere |
| 31 | 21.967 | d31 | air |  |
| 32 | 218.008 | 4.67 | 1.6668 / 33 | element 19 |
| 33 | -40.214 | 1.7 | 1.55332 / 71.7 | element 20 |
| 34 | 55.356 | d34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | 1.56342E-06 | 4.17422E-09 | 1.65347E-11 | -3.31421E-13 | 8.6122E-16 |
| 29 | 0 | 2.39106E-05 | 2.07325E-08 | 5.03201E-11 | 9.52529E-14 | 4.5936E-16 |
| 30 | 0 | -2.73965E-06 | -1.69162E-09 | -2.49633E-11 | 3.4487E-14 | -9.82913E-17 |
| 34 | 0 | -6.17719E-06 | -4.13751E-09 | -5.99556E-11 | 2.95904E-13 | -5.94251E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.52 | mm | 0.0701 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 42.99 | mm | 0.172 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.59 | mm | 0.0984 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.66 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
