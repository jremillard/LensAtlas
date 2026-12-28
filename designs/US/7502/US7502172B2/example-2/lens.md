# Zoom lens, 7 elements, 6.5 to 18.7 mm, f/3.3 to 6

- lens: US7502172B2/example-2
- source: US7502172B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 18.7
- f_number: 3.3 to 6
- half_field_deg: 31.81 to 11.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.5 to 18.7 mm at
f/3.3 to 6, with a half field of 31.81 to 11.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.3 | 31.81 | 13.21 | 2.35 | 2.29 |
| 2 | 10.8 | 4.3 | 18.75 | 6.2 | 6.06 | 1.79 |
| 3 | 18.7 | 6 | 11.125 | 1.21 | 11.49 | 2.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.52 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 65.93 | d2 | air | asphere |
| 3 | 5.67 | 1.24 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -64.38 | 0.1 | air |  |
| 5 | infinity | 0.16 | air | stop |
| 6 | 7.27 | 1.6 | 1.8061 / 40.92 | element 3 |
| 7 | -11.61 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -11.61 | 0.6 | 1.80518 / 25.42 | element 5 |
| 9 | 3.13 | d9 | air |  |
| 10 | -26.48 | 1.96 | 1.52542 / 55.78 | element 6 |
| 11 | -7.95 | d11 | air | asphere |
| 12 | 12.66 | 0.8 | 1.52542 / 55.78 | element 7, asphere |
| 13 | 87.29 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.0411 | 6.7069E-04 | -7.8503E-06 | -1.83E-07 | 3.4301E-09 |
| 2 | -3.2798 | 5.0207E-04 | 1.5198E-05 | -1.1126E-06 | 1.4226E-08 |
| 3 | -1.8486 | 4.0743E-04 | 6.9464E-05 | -1.3137E-05 | 0 |
| 11 | -1.1386 | -3.2091E-04 | -1.9734E-05 | 5.8425E-07 | 0 |
| 12 | -52.2476 | 1.1369E-03 | -1.1048E-04 | 2.6042E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.7 | mm | 0.0748 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
