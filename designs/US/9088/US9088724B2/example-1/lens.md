# Zoom lens, 12 elements, 4.56 to 87.45 mm, f/2.98 to 6.97

- lens: US9088724B2/example-1
- source: US9088724B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.56 to 87.45
- f_number: 2.98 to 6.97
- half_field_deg: 40.73 to 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.56 to 87.45 mm at f/2.98 to
6.97, with a half field of 40.73 to 2.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.56 | 2.98 | 40.73 | 0.35 | 18.31 | 1.9 | 3.73 | 3.3 |
| 2 | 20.88 | 4.93 | 9.605 | 10.81 | 5.88 | 4.21 | 9.58 | 2.48 |
| 3 | 87.45 | 6.97 | 2.46 | 20.4 | 0.1 | 4.13 | 15.96 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.316 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 20.781 | 0.1 | air |  |
| 3 | 17.99 | 2.8 | 1.59282 / 68.63 | element 2, asphere |
| 4 | -72.292 | d4 | air | asphere |
| 5 | -63.768 | 0.4 | 2.001 / 29.13 | element 3 |
| 6 | 9.706 | 1.75 | air |  |
| 7 | -40.569 | 0.4 | 1.72903 / 54.04 | element 4, asphere |
| 8 | 10.06 | 2.15 | 1.94595 / 17.98 | element 5 |
| 9 | -64.282 | 0.6 | air |  |
| 10 | -14.698 | 0.4 | 1.883 / 40.8 | element 6 |
| 11 | -52.918 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 5.427 | 1.6 | 1.59201 / 67.02 | element 7, asphere |
| 14 | -41.053 | 0.38 | air | asphere |
| 15 | 7.909 | 0.81 | 1.6516 / 58.55 | element 8 |
| 16 | 9.194 | 0.32 | 2.00069 / 25.46 | element 9 |
| 17 | 4.577 | 0.4 | air |  |
| 18 | 8.245 | 1.2 | 1.6968 / 55.53 | element 10 |
| 19 | -55.924 | d19 | air |  |
| 20 | 100.386 | 0.38 | 1.6516 / 58.55 | element 11 |
| 21 | 5.404 | d21 | air |  |
| 22 | 89.154 | 1.92 | 1.6935 / 53.21 | element 12 |
| 23 | -9.106 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.8543E-06 | 3.27528E-08 | 2.01131E-10 |
| 4 | 0 | 9.58006E-06 | 5.17154E-08 | 0 |
| 7 | -108.071 | -7.36982E-05 | 4.29192E-06 | -4.87693E-08 |
| 13 | 0 | -5.33289E-04 | -7.06333E-06 | -3.68233E-07 |
| 14 | 0 | 3.43038E-04 | -3.34905E-06 | 1.28017E-07 |
| 23 | 0 | 6.81915E-04 | -9.11597E-06 | 4.96046E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.73 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.88 | mm | 0.0835 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 87.45 | mm | 0.35 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
