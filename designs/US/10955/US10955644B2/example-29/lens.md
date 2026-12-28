# Zoom lens, 21 elements, 103.33 to 397.4 mm, f/4.55 to 5.8

- lens: US10955644B2/example-29
- source: US10955644B2
- example: Example 29, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.33 to 397.4
- f_number: 4.55 to 5.8
- half_field_deg: 5.96 to 1.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements and 2 aspheric surfaces. The
focal length is 103.33 to 397.4 mm at f/4.55 to 5.8, with a half field of 5.96 to 1.54 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d19 | d26 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103.33 | 4.55 | 5.96 | 6 | 84.52 | 2.8 | 4.78 | 15.24 | 16.05 |
| 2 | 202.61 | 5.07 | 3.03 | 50.31 | 39.73 | 3.29 | 8.83 | 11.5 | 15.74 |
| 3 | 397.4 | 5.8 | 1.545 | 88.25 | 1.5 | 3.57 | 3.16 | 14.26 | 18.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.886 | 3 | 1.48749 / 70.23 | element 1 |
| 2 | 88.93 | 10.5 | 1.497 / 81.54 | element 2 |
| 3 | -489.374 | 0.2 | air |  |
| 4 | 106.945 | 2.6 | 1.801 / 34.97 | element 3 |
| 5 | 74.65 | 10.5 | 1.43875 / 94.66 | element 4 |
| 6 | 489.383 | d6 | air |  |
| 7 | -453.239 | 2.2 | 1.497 / 81.54 | element 5 |
| 8 | 36.19 | 5 | 1.85478 / 24.8 | element 6 |
| 9 | 50.659 | 3.61 | air |  |
| 10 | -108.632 | 1.8 | 1.72916 / 54.68 | element 7 |
| 11 | 245.978 | d11 | air |  |
| 12 | 42.751 | 7 | 1.6935 / 53.21 | element 8, asphere |
| 13 | 183.936 | 0.5 | air |  |
| 14 | 35.153 | 7 | 1.497 / 81.54 | element 9 |
| 15 | 477.974 | 2 | air |  |
| 16 | infinity | 1.75 | air | stop |
| 17 | 97.374 | 1.6 | 1.91082 / 35.25 | element 10 |
| 18 | 20.389 | 9 | 1.497 / 81.54 | element 11 |
| 19 | -539.804 | d19 | air |  |
| 20 | 306.347 | 3.8 | 1.801 / 34.97 | element 12 |
| 21 | -43.927 | 1.2 | 1.713 / 53.87 | element 13 |
| 22 | 87.301 | 1.52 | air |  |
| 23 | -148.141 | 1.2 | 1.6968 / 55.53 | element 14 |
| 24 | 61.246 | 3.5 | air |  |
| 25 | 24.17 | 5.79 | 1.497 / 81.54 | element 15, asphere |
| 26 | -61.526 | d26 | air |  |
| 27 | 52.552 | 1.2 | 1.7725 / 49.6 | element 16 |
| 28 | 16.773 | 2.26 | 1.71736 / 29.52 | element 17 |
| 29 | 22.03 | d29 | air |  |
| 30 | -49.651 | 1.2 | 1.7725 / 49.6 | element 18 |
| 31 | 21.519 | 2.3 | 1.80518 / 25.42 | element 19 |
| 32 | 74.674 | d32 | air |  |
| 33 | 108.115 | 6 | 1.62004 / 36.26 | element 20 |
| 34 | -24.113 | 0.2 | air |  |
| 35 | -24.157 | 1.8 | 1.94595 / 17.98 | element 21 |
| 36 | -38.17 | 44.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -9.07612E-07 | -6.61273E-10 | -2.55292E-13 |
| 25 | 0 | -1.48006E-05 | -7.22545E-09 | 4.32608E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.33 | mm | 0.413 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 202.61 | mm | 0.81 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 397.4 | mm | 1.59 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
