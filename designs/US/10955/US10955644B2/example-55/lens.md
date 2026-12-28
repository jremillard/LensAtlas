# Zoom lens, 22 elements, 141.99 to 392.01 mm, f/4.58

- lens: US10955644B2/example-55
- source: US10955644B2
- example: Example 55, TABLE-US-00057 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.99 to 392.01
- f_number: 4.58
- half_field_deg: 4.38 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 141.99 to 392.01 mm at f/4.58, with a half field of 4.38 to 1.58 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 141.99 | 4.58 | 4.385 | 13.79 | 48.78 | 16.83 | 6.98 |
| 2 | 239.97 | 4.58 | 2.59 | 71.91 | 33.26 | 11.95 | 13.24 |
| 3 | 392.01 | 4.58 | 1.585 | 100.76 | 1.5 | 5.49 | 28.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.62 | 8.85 | 1.48749 / 70.23 | element 1 |
| 2 | -773.957 | 0.4 | air |  |
| 3 | 149.928 | 3 | 1.72047 / 34.71 | element 2 |
| 4 | 89.527 | 11.59 | 1.43875 / 94.66 | element 3 |
| 5 | 678.553 | d5 | air |  |
| 6 | 369.96 | 2.2 | 1.48749 / 70.23 | element 4 |
| 7 | 42.213 | 6.91 | 1.84666 / 23.78 | element 5 |
| 8 | 56.569 | 12.45 | air |  |
| 9 | -111.11 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 416.091 | d10 | air |  |
| 11 | 46.022 | 7.08 | 1.744 / 44.78 | element 7 |
| 12 | 241.991 | 1.33 | air |  |
| 13 | 32.132 | 9.27 | 1.497 / 81.54 | element 8 |
| 14 | -272.923 | 2.01 | 1.734 / 51.47 | element 9 |
| 15 | 27.349 | 3.94 | air |  |
| 16 | 50.953 | 2 | 1.85478 / 24.8 | element 10 |
| 17 | 30.906 | 4.97 | 1.497 / 81.54 | element 11 |
| 18 | 53.513 | 3.91 | air |  |
| 19 | infinity | 4 | air | stop |
| 20 | 30.646 | 10 | 1.497 / 81.54 | element 12, asphere |
| 21 | -74.277 | d21 | air | asphere |
| 22 | 958.752 | 1 | 1.72916 / 54.68 | element 13 |
| 23 | 32.782 | 2 | 1.85478 / 24.8 | element 14 |
| 24 | 35.714 | d24 | air |  |
| 25 | -1485.787 | 1.22 | 1.7552 / 27.51 | element 15 |
| 26 | 51.583 | 2.84 | air |  |
| 27 | 55.24 | 4.5 | 1.51633 / 64.14 | element 16 |
| 28 | -57.664 | 3 | air |  |
| 29 | -367.327 | 2.8 | 1.85478 / 24.8 | element 17 |
| 30 | -55.187 | 1 | 1.59282 / 68.63 | element 18 |
| 31 | 37.006 | 2.21 | air |  |
| 32 | -106.091 | 1 | 1.7725 / 49.6 | element 19 |
| 33 | 87.825 | 3 | air |  |
| 34 | 60.683 | 3.7 | 1.673 / 38.15 | element 20 |
| 35 | -98.565 | 27 | air |  |
| 36 | 37.187 | 6 | 1.738 / 32.26 | element 21 |
| 37 | -194.34 | 1.5 | 1.8081 / 22.76 | element 22 |
| 38 | 76.125 | 26.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -4.35494E-06 | -3.52224E-09 | 2.85782E-12 |
| 21 | 0 | 1.94045E-06 | -2.72541E-09 | 5.17297E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.99 | mm | 0.568 | printed | TABLE-US-00057 or the text next to it |
| f_2 | focal length | position 2 | 239.97 | mm | 0.96 | printed | TABLE-US-00057 or the text next to it |
| f_3 | focal length | position 3 | 392.01 | mm | 1.57 | printed | TABLE-US-00057 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
