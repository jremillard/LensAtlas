# Zoom lens, 7 elements, 6.59 to 31.61 mm, f/2.94 to 8

- lens: US7502172B2/example-18
- source: US7502172B2
- example: Example 18, TABLE-US-00052 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.59 to 31.61
- f_number: 2.94 to 8
- half_field_deg: 29.87 to 6.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.59 to 31.61 mm at
f/2.94 to 8, with a half field of 29.87 to 6.26 degrees. The table gives 3 positions.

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
| 1 | 6.59 | 2.94 | 29.87 | 18.44 | 2.55 | 2.96 |
| 2 | 14.07 | 4.69 | 13.911 | 8.35 | 10.04 | 1.51 |
| 3 | 31.61 | 8 | 6.261 | 1.17 | 22.95 | 2.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.957 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 27.924 | d2 | air | asphere |
| 3 | 5.876 | 1.29 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -19.955 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -19.955 | 0.64 | 1.48749 / 70.23 | element 4 |
| 6 | -34.624 | 0.1 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 12.534 | 2.14 | 1.92286 / 18.9 | element 5 |
| 9 | 3.811 | d9 | air |  |
| 10 | -23.691 | 2.36 | 1.52542 / 55.78 | element 6 |
| 11 | -5.644 | d11 | air | asphere |
| 12 | -18.529 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -29.667 | 0.29 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.211 | -1.11916E-04 | -2.65958E-06 | 3.4323E-07 | -6.14939E-09 |
| 2 | 9.879 | 6.85835E-05 | -2.66199E-05 | 1.55893E-06 | -2.75621E-08 |
| 3 | -0.293 | -5.00819E-04 | -2.87026E-05 | 1.61429E-06 | 0 |
| 11 | -1.825 | 1.73237E-04 | -2.95462E-05 | 1.14852E-06 | -1.86965E-08 |
| 12 | 10.769 | -1.92977E-04 | 9.27715E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.59 | mm | 0.0264 | printed | TABLE-US-00052 or the text next to it |
| f_2 | focal length | position 2 | 14.07 | mm | 0.0563 | printed | TABLE-US-00052 or the text next to it |
| f_3 | focal length | position 3 | 31.61 | mm | 0.126 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
