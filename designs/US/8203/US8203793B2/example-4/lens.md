# Zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.17 to 2.91

- lens: US8203793B2/example-4
- source: US8203793B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.17 to 2.91
- half_field_deg: 52.7 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 16.48 to 33.95
mm at f/2.17 to 2.91, with a half field of 52.7 to 32.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d16 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.17 | 52.7 | 27.32 | 0.93 | 10.43 | 36.24 |
| 2 | 24.02 | 2.46 | 42.01 | 10.31 | 5.03 | 6.33 | 45.01 |
| 3 | 33.95 | 2.91 | 32.51 | 0.41 | 10.14 | 1.22 | 56.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4738.04 | 2.3 | 1.788 / 47.4 | element 1, asphere |
| 2 | 20.47 | 9.42 | air |  |
| 3 | 63.482 | 1.8 | 1.834 / 37.2 | element 2 |
| 4 | 42.877 | 0.16 | 1.52421 / 51.4 | element 3 |
| 5 | 44.912 | 6.2 | air | asphere |
| 6 | -66.557 | 1.6 | 1.804 / 46.6 | element 4 |
| 7 | -10056.225 | 0.15 | air |  |
| 8 | 56.867 | 4.5 | 1.80518 / 25.4 | element 5 |
| 9 | -1874.518 | d9 | air |  |
| 10 | 151.952 | 1.3 | 1.80518 / 25.4 | element 6 |
| 11 | 34.226 | 5.2 | 1.54072 / 47.2 | element 7 |
| 12 | -465.851 | 0.15 | air |  |
| 13 | 124.979 | 2.55 | 1.804 / 46.6 | element 8 |
| 14 | -158.347 | 6.67 | air |  |
| 15 | 78.911 | 3.8 | 1.62299 / 58.2 | element 9 |
| 16 | -59.908 | d16 | air |  |
| 17 | infinity | 1.9 | air | stop |
| 18 | -116.563 | 1.4 | 1.883 / 40.8 | element 10 |
| 19 | -1447.804 | 2.36 | air |  |
| 20 | -42.942 | 1.1 | 1.673 / 38.2 | element 11 |
| 21 | 32.978 | 5.5 | 1.86 / 19.5 | element 12 |
| 22 | -1666.998 | d22 | air |  |
| 23 | 24.477 | 8.5 | 1.54814 / 45.8 | element 13 |
| 24 | -24.695 | 1.2 | 1.801 / 35 | element 14 |
| 25 | -46.146 | 0.2 | air |  |
| 26 | 150.8 | 1.2 | 1.89676 / 23 | element 15 |
| 27 | 15.57 | 6.95 | 1.54814 / 45.8 | element 16 |
| 28 | 147.222 | 0.2 | air |  |
| 29 | 115.818 | 2.9 | 1.6398 / 34.5 | element 17 |
| 30 | -124.219 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1618600 | 1.80026E-05 | -2.76867E-08 | 3.3938E-11 | -2.65233E-14 | 1.00913E-17 |
| 5 | 3.55823 | 8.40108E-06 | 1.09251E-08 | -1.21324E-10 | -1.67752E-13 | 7.17719E-16 |
| 30 | -47.3949 | 8.04116E-06 | 3.07642E-08 | -1.16757E-10 | -9.2135E-14 | 1.62662E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.24 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.02 | mm | 0.0961 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.01 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.23 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
