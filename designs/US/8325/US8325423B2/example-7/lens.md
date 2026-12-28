# Zoom lens, 11 elements, 6.07 to 18.77 mm, f/1.85 to 2.38

- lens: US8325423B2/example-7
- source: US8325423B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.07 to 18.77
- f_number: 1.85 to 2.38
- half_field_deg: 39.23 to 13.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.07 to 18.77 mm at
f/1.85 to 2.38, with a half field of 39.23 to 13.76 degrees. The table gives 5 positions.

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
| 1 | 6.07 | 1.85 | 39.23 | 0.3 | 21.11 | 3.77 | 4.34 |
| 2 | 12.73 | 2.18 | 20.005 | 7.57 | 6.31 | 6.69 | 6.13 |
| 3 | 23.52 | 2.54 | 10.955 | 16.03 | 1.09 | 12.3 | 5.29 |
| 4 | 8.24 | 1.97 | 29.9 | 2.83 | 13.62 | 4.76 | 5.08 |
| 5 | 18.77 | 2.38 | 13.755 | 12.94 | 2.35 | 9.41 | 6.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.493 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.819 | 3.71 | 1.816 / 46.62 | element 2 |
| 3 | 183.549 | d3 | air |  |
| 4 | 63.282 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.498 | 5.04 | air |  |
| 6 | -36.519 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 15.608 | 1.32 | air | asphere |
| 8 | 23.651 | 2.08 | 2.00069 / 25.46 | element 5 |
| 9 | -188.878 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 11.952 | 2.24 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -84.433 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 9.56 | 2.44 | 1.7725 / 49.6 | element 7 |
| 15 | 17.376 | 0.7 | 1.74 / 28.3 | element 8 |
| 16 | 6.253 | 1.97 | air |  |
| 17 | -40.03 | 0.7 | 1.69895 / 30.13 | element 9 |
| 18 | 12.75 | 2.61 | 1.497 / 81.61 | element 10 |
| 19 | -10.553 | d19 | air | asphere |
| 20 | 11.804 | 2.55 | 1.497 / 81.54 | element 11, asphere |
| 21 | 71.445 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.88874E-05 | -1.28328E-06 | 3.13845E-09 | -8.86196E-11 |
| 7 | 0 | -7.29768E-05 | -1.42649E-06 | -9.39329E-09 | 1.05903E-10 |
| 11 | 0 | -2.87417E-05 | -3.33033E-07 | -3.40624E-09 | 0 |
| 12 | 0 | 9.32699E-05 | -2.78366E-07 | 0 | 0 |
| 19 | 0 | 7.48009E-06 | 1.9858E-07 | -8.1078E-08 | 0 |
| 20 | 0 | -2.49722E-05 | -7.43539E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.52 | mm | 0.0941 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 8.24 | mm | 0.033 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 18.77 | mm | 0.0751 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
