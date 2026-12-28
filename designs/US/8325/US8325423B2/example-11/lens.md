# Zoom lens, 11 elements, 6.07 to 18.78 mm, f/1.85 to 2.4

- lens: US8325423B2/example-11
- source: US8325423B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.07 to 18.78
- f_number: 1.85 to 2.4
- half_field_deg: 38.97 to 13.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.07 to 18.78 mm at
f/1.85 to 2.4, with a half field of 38.97 to 13.74 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.07 | 1.85 | 38.97 | 0.71 | 21.11 | 5.03 | 3.5 |
| 2 | 12.73 | 2.16 | 19.905 | 7.96 | 6.03 | 7.7 | 5.51 |
| 3 | 23.51 | 2.59 | 10.895 | 16.17 | 1.2 | 13.98 | 4.26 |
| 4 | 8.23 | 1.95 | 29.69 | 3.45 | 13.39 | 5.54 | 4.52 |
| 5 | 18.78 | 2.4 | 13.745 | 12.76 | 1.91 | 10.81 | 5.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.422 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.982 | 3.65 | 1.816 / 46.62 | element 2 |
| 3 | 173.616 | d3 | air |  |
| 4 | 85.877 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.673 | 3.97 | air |  |
| 6 | 307.488 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 14.178 | 2.64 | air | asphere |
| 8 | 24.905 | 1.63 | 1.92286 / 20.88 | element 5 |
| 9 | 243.771 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 14.962 | 2.07 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -65.687 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 6.929 | 2.69 | 1.497 / 81.54 | element 7 |
| 15 | 18.683 | 0.59 | 1.80518 / 25.42 | element 8 |
| 16 | 5.804 | 1.78 | air |  |
| 17 | -22.605 | 0.73 | 1.92286 / 20.88 | element 9 |
| 18 | -1284.735 | 2.24 | 1.58313 / 59.38 | element 10 |
| 19 | -10.215 | d19 | air | asphere |
| 20 | 11.801 | 2.62 | 1.497 / 81.54 | element 11, asphere |
| 21 | 107.003 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.59918E-04 | 2.84008E-06 | -4.46572E-08 | 8.52526E-11 |
| 7 | 0 | -3.00603E-04 | 2.98377E-06 | -7.14642E-08 | 3.51419E-10 |
| 11 | 0 | 3.05204E-06 | -4.79667E-07 | -5.23699E-09 | 0 |
| 12 | 0 | 8.81792E-05 | -7.5538E-07 | 0 | 0 |
| 19 | 0 | 6.29657E-05 | 1.43686E-07 | -3.38587E-08 | 0 |
| 20 | 0 | -1.25621E-05 | 3.85445E-07 | -5.46258E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 23.51 | mm | 0.094 | printed | TABLE-US-00011 or the text next to it |
| f_4 | focal length | position 4 | 8.23 | mm | 0.0329 | printed | TABLE-US-00011 or the text next to it |
| f_5 | focal length | position 5 | 18.78 | mm | 0.0751 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
