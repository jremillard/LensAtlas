# Zoom lens, 12 elements, 6.06 to 18.78 mm, f/1.88 to 2.51

- lens: US8325423B2/example-2
- source: US8325423B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 18.78
- f_number: 1.88 to 2.51
- half_field_deg: 39 to 13.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 6.06 to 18.78 mm at
f/1.88 to 2.51, with a half field of 39 to 13.72 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.88 | 39 | 0.48 | 19.49 | 5.81 | 3.23 |
| 2 | 12.73 | 2.23 | 19.805 | 7.72 | 6.24 | 9.46 | 5.18 |
| 3 | 23.49 | 2.71 | 10.92 | 14.78 | 1.19 | 16.68 | 4.97 |
| 4 | 8.18 | 2 | 29.815 | 2.99 | 12.74 | 6.78 | 4.16 |
| 5 | 18.78 | 2.51 | 13.72 | 11.7 | 2.09 | 13.34 | 5.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.234 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 26.431 | 3.4 | 1.816 / 46.62 | element 2 |
| 3 | 304.697 | d3 | air |  |
| 4 | 58.742 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.027 | 4.28 | air |  |
| 6 | -37.316 | 1 | 1.6935 / 53.21 | element 4, asphere |
| 7 | 27.854 | 1.53 | air | asphere |
| 8 | 25.275 | 1.91 | 1.92286 / 20.88 | element 5 |
| 9 | -1287.866 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 14.062 | 2.11 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -229.434 | 0.01 | air | asphere |
| 13 | infinity | 0.16 | air |  |
| 14 | 8.396 | 2.43 | 1.58913 / 61.14 | element 7 |
| 15 | 25.547 | 0.7 | 1.74077 / 27.79 | element 8 |
| 16 | 6.543 | 1.66 | air |  |
| 17 | -45.415 | 0.7 | 1.76182 / 26.52 | element 9 |
| 18 | 13.788 | 2.5 | 1.58313 / 59.38 | element 10 |
| 19 | -12.682 | d19 | air | asphere |
| 20 | 14.086 | 3 | 1.7432 / 49.34 | element 11, asphere |
| 21 | -61.445 | 0.8 | 1.69895 / 30.13 | element 12 |
| 22 | 50.317 | d22 | air |  |
| 23 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.22305E-04 | -3.78786E-06 | 1.6367E-08 | -3.83663E-10 |
| 7 | 0 | 4.70833E-05 | -3.49825E-06 | -1.99464E-08 | 2.89545E-10 |
| 11 | -0.862 | 5.16574E-05 | 1.85386E-07 | 0 | 0 |
| 12 | 0 | 9.42257E-05 | 0 | 0 | 0 |
| 19 | 0 | 1.62253E-05 | 1.15227E-07 | 0 | 0 |
| 20 | 0 | -5.48767E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.49 | mm | 0.094 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 8.18 | mm | 0.0327 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 18.78 | mm | 0.0751 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
