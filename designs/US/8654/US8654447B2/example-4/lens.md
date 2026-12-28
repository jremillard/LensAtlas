# Zoom lens, 11 elements, 5.09 to 24.38 mm, f/3.61 to 5.82

- lens: US8654447B2/example-4
- source: US8654447B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 24.38
- f_number: 3.61 to 5.82
- half_field_deg: 40.76 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image stabilization zoom lens". It has 11
elements and 8 aspheric surfaces. The focal length is 5.09 to 24.38 mm at f/3.61 to 5.82, with a
half field of 40.76 to 8.81 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.61 | 40.76 | 0.6 | 6.15 | 11.15 | 4.25 | 1.37 |
| 2 | 11.01 | 4.17 | 18.8 | 4.15 | 2.59 | 6.69 | 6.61 | 3.48 |
| 3 | 24.38 | 5.82 | 8.81 | 6.24 | 0.5 | 1.37 | 8.61 | 6.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -196.178 | 0.8 | 2.00178 / 19.32 | element 1 |
| 2 | 15.848 | 1.13 | air |  |
| 3 | infinity | 8.4 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 11.321 | 2.8 | 1.8208 / 42.71 | element 2, asphere |
| 6 | -20.878 | d6 | air | asphere |
| 7 | -14.827 | 0.5 | 1.864 / 40.58 | element 3, asphere |
| 8 | 6.152 | 1.02 | air | asphere |
| 9 | -22.296 | 0.45 | 1.883 / 40.8 | element 4 |
| 10 | 9.189 | 1.15 | 1.92286 / 18.9 | element 5 |
| 11 | 161.222 | d11 | air |  |
| 12 | 15.489 | 1.1 | 1.6779 / 55.34 | element 6, asphere |
| 13 | -18.884 | 0.2 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 11.647 | 2.86 | 1.62299 / 58.12 | element 7, asphere |
| 16 | -7.052 | 0.54 | 1.84666 / 23.78 | element 8 |
| 17 | -12.334 | d17 | air |  |
| 18 | -34.753 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 6.089 | 2.25 | 1.4971 / 81.56 | element 10 |
| 20 | -248.863 | d20 | air | asphere |
| 21 | 98.752 | 2.15 | 2.0033 / 28.27 | element 11 |
| 22 | -13.57 | 3.43 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.17199E-04 | 4.67326E-07 | -4.83899E-09 | -4.985E-10 |
| 6 | 0 | 8.62164E-05 | 1.22948E-06 | -4.70691E-08 | 2.02796E-10 |
| 7 | 0 | 3.41203E-04 | 2.11567E-05 | -3.76402E-07 | 0 |
| 8 | 0 | -6.99718E-04 | 1.42343E-05 | 3.65675E-06 | 0 |
| 12 | 0 | -4.51883E-05 | -1.49311E-04 | 2.39204E-05 | -1.5543E-06 |
| 13 | 0 | 7.59634E-05 | -1.11311E-04 | 1.63791E-05 | -1.06863E-06 |
| 15 | 0 | -2.0739E-04 | 3.99255E-06 | -2.28648E-07 | 5.67023E-09 |
| 20 | 0 | 6.22513E-04 | 9.23295E-06 | -1.97445E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.01 | mm | 0.044 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 24.38 | mm | 0.0975 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
