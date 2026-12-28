# Zoom lens, 12 elements, 14.23 to 41.18 mm, f/3.57 to 6.14

- lens: US8320052B2/example-4
- source: US8320052B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.23 to 41.18
- f_number: 3.57 to 6.14
- half_field_deg: 39.7 to 15.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 14.23 to
41.18 mm at f/3.57 to 6.14, with a half field of 39.7 to 15.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.23 | 3.57 | 39.705 | 30.13 | 2.66 | 3.65 |
| 2 | 24.18 | 4.59 | 25.39 | 15.09 | 1.82 | 19.64 |
| 3 | 41.18 | 6.14 | 15.105 | 1 | 14.92 | 20.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.5 | 1.85 | 1.7725 / 49.6 | element 1 |
| 2 | 23.518 | 3.43 | air |  |
| 3 | 132.555 | 2 | 1.58313 / 59.38 | element 2 |
| 4 | 15.816 | 9.06 | air | asphere |
| 5 | 29.353 | 2.5 | 1.84666 / 23.78 | element 3 |
| 6 | 52.958 | d6 | air |  |
| 7 | 53.976 | 3.86 | 1.883 / 40.76 | element 4 |
| 8 | -88.146 | 1.6 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 11.857 | 4 | 1.497 / 81.54 | element 5, asphere |
| 11 | 1107.663 | 1 | 1.91082 / 35.25 | element 6 |
| 12 | 19.524 | 2.62 | air |  |
| 13 | 121.265 | 1 | 1.5927 / 35.31 | element 7 |
| 14 | 13.881 | 0.4 | air |  |
| 15 | 10.534 | 4 | 1.51742 / 52.43 | element 8 |
| 16 | 14.494 | 0.69 | air |  |
| 17 | 13.084 | 6.32 | 1.497 / 81.61 | element 9, asphere |
| 18 | 464.994 | d18 | air | asphere |
| 19 | 88.09 | 1 | 1.834 / 37.16 | element 10 |
| 20 | 26.836 | 0.4 | 1.63387 / 23.38 | element 11 |
| 21 | 34.866 | d21 | air | asphere |
| 22 | -211.481 | 2.9 | 1.7859 / 44.2 | element 12 |
| 23 | -35.144 | 10 | air |  |
| 24 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.544 | 1.42195E-07 | -1.43353E-07 | 1.73742E-09 | -9.1369E-12 | 1.69301E-14 |
| 10 | -0.209 | 2.72061E-05 | 1.27547E-07 | 2.58868E-09 | 2.6341E-11 | 0 |
| 17 | -2.603 | 7.2689E-06 | -1.07693E-06 | -3.21463E-08 | -3.37906E-11 | 0 |
| 18 | 9.831 | 7.38728E-05 | 2.37049E-07 | -3.23747E-08 | 2.7859E-10 | 0 |
| 21 | 0 | 9.75011E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.23 | mm | 0.0569 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.18 | mm | 0.0967 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
