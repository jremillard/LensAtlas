# Zoom lens, 7 elements, 6.51 to 18.59 mm, f/3.03 to 6

- lens: US7502172B2/example-10
- source: US7502172B2
- example: Example 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.51 to 18.59
- f_number: 3.03 to 6
- half_field_deg: 30.25 to 10.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.51 to 18.59 mm at
f/3.03 to 6, with a half field of 30.25 to 10.59 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.51 | 3.03 | 30.25 | 12.97 | 2.3 | 2.66 |
| 2 | 10.85 | 4.15 | 17.795 | 6.84 | 6.5 | 2.32 |
| 3 | 18.59 | 6 | 10.585 | 2.43 | 12.85 | 2.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.342 | 0.9 | 1.49585 / 81.29 | element 1, asphere |
| 2 | 24.778 | d2 | air | asphere |
| 3 | 4.605 | 1.53 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -19.256 | 0.3 | air | asphere |
| 5 | 18.633 | 1.08 | 1.788 / 47.37 | element 3 |
| 6 | -18.633 | 0.01 | 1.56384 / 60.67 | element 4 |
| 7 | -18.633 | 0.5 | 1.80518 / 25.42 | element 5 |
| 8 | 3.297 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -70.515 | 2.34 | 1.52542 / 55.78 | element 6 |
| 11 | -6.314 | d11 | air | asphere |
| 12 | -11.608 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -10.178 | 0.13 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.452 | -7.3668E-05 | -5.3921E-06 | 2.67986E-07 | -3.93094E-09 |
| 2 | 1.669 | 6.12523E-04 | -3.17858E-05 | 1.00832E-06 | -1.31321E-08 |
| 3 | 0.05 | -7.13822E-04 | 1.59206E-05 | 0 | 0 |
| 4 | 39.707 | 1.97205E-03 | 8.50652E-05 | 0 | 0 |
| 11 | -2.436 | -4.92654E-04 | -1.21534E-06 | 5.08409E-07 | -9.44459E-09 |
| 12 | -2.062 | -2.07213E-03 | 6.44774E-05 | 1.6431E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.51 | mm | 0.026 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 10.85 | mm | 0.0434 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
