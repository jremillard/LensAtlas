# Zoom lens, 7 elements, 6.53 to 19.53 mm, f/3.08 to 6

- lens: US7502172B2/example-16
- source: US7502172B2
- example: Example 16, TABLE-US-00046 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 19.53
- f_number: 3.08 to 6
- half_field_deg: 29.64 to 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.53 to 19.53 mm at
f/3.08 to 6, with a half field of 29.64 to 10.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.53 | 3.08 | 29.64 | 14.14 | 2.35 | 2.27 |
| 2 | 11.18 | 4.22 | 17.385 | 7.02 | 6.76 | 1.88 |
| 3 | 19.53 | 6 | 10.155 | 1.64 | 13.36 | 2.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.722 | 0.92 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 24.383 | d2 | air | asphere |
| 3 | 5.978 | 1.78 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -7.11 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -7.11 | 1.17 | 1.48749 / 70.23 | element 4 |
| 6 | -25.129 | 0.1 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 19.667 | 1.34 | 1.92286 / 18.9 | element 5 |
| 9 | 3.966 | d9 | air |  |
| 10 | -72.976 | 2.46 | 1.52542 / 55.78 | element 6 |
| 11 | -5.477 | d11 | air | asphere |
| 12 | -71.478 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | 58.292 | 0.23 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.56 | -1.30819E-04 | -4.39392E-06 | 3.95509E-07 | -4.29437E-09 |
| 2 | -4.801 | 8.85323E-05 | -9.61643E-06 | 4.34121E-07 | 3.74699E-09 |
| 3 | -0.486 | -8.31598E-04 | -2.95169E-05 | -1.18596E-06 | 0 |
| 11 | -3.079 | -7.41409E-04 | -2.81216E-06 | 1.39026E-06 | -4.3141E-08 |
| 12 | 309.973 | -4.76487E-04 | 2.74533E-05 | 8.84682E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | TABLE-US-00046 or the text next to it |
| f_2 | focal length | position 2 | 11.18 | mm | 0.0447 | printed | TABLE-US-00046 or the text next to it |
| f_3 | focal length | position 3 | 19.53 | mm | 0.0781 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
