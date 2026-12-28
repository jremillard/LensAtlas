# Zoom lens, 8 elements, 6.5 to 24.92 mm, f/2.88 to 6.9

- lens: US7502172B2/example-11
- source: US7502172B2
- example: Example 11, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 24.92
- f_number: 2.88 to 6.9
- half_field_deg: 30.36 to 8.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.5 to 24.92 mm at
f/2.88 to 6.9, with a half field of 30.36 to 8.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.88 | 30.365 | 15.16 | 2.26 | 2.41 |
| 2 | 12.85 | 4.36 | 14.94 | 6.28 | 8.5 | 1.71 |
| 3 | 24.92 | 6.9 | 8.045 | 1.11 | 17.96 | 1.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.632 | 0.9 | 1.49585 / 81.29 | element 1, asphere |
| 2 | 48.824 | d2 | air | asphere |
| 3 | 5.846 | 1.46 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -47.738 | 0.05 | air | asphere |
| 5 | 6.39 | 1.03 | 1.51633 / 64.14 | element 3 |
| 6 | 105.18 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 89.402 | 0.81 | 1.788 / 47.37 | element 4 |
| 9 | 266.679 | 0.01 | 1.56384 / 60.67 | element 5 |
| 10 | 266.679 | 0.5 | 1.80518 / 25.42 | element 6 |
| 11 | 3.211 | d11 | air |  |
| 12 | 431.826 | 2.82 | 1.52542 / 55.78 | element 7 |
| 13 | -6.529 | d13 | air | asphere |
| 14 | 29.544 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -2115.094 | 0.18 | air |  |
| 16 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.601 | 1.44022E-04 | -1.15649E-05 | 2.38162E-07 | -1.48559E-09 |
| 2 | 64.783 | 1.37819E-04 | -1.45767E-05 | 2.73389E-07 | -2.67809E-09 |
| 3 | -0.814 | -1.62814E-05 | -2.80654E-05 | 0 | 0 |
| 4 | 27.287 | 1.43091E-04 | -3.59649E-05 | 0 | 0 |
| 13 | -3.476 | -7.88267E-04 | 2.36626E-05 | -5.40533E-07 | 9.37644E-09 |
| 14 | -708.771 | -1.09477E-05 | -4.94946E-05 | 2.4557E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 12.85 | mm | 0.0514 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 24.92 | mm | 0.0997 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
