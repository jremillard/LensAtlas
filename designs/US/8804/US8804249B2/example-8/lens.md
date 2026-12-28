# Zoom lens, 9 elements, 6.1 to 23.42 mm, f/2.54 to 3.61

- lens: US8804249B2/example-8
- source: US8804249B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 23.42
- f_number: 2.54 to 3.61
- half_field_deg: 37.89 to 10.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 6.1 to 23.42 mm at f/2.54 to
3.61, with a half field of 37.89 to 10.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.54 | 37.89 | 0.3 | 18 | 7.68 | 2.8 |
| 2 | 11.83 | 2.94 | 21.45 | 4.7 | 7.26 | 7.52 | 5.94 |
| 3 | 23.42 | 3.61 | 10.96 | 9.99 | 1 | 9.46 | 8.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.833 | 0.7 | 1.92286 / 18.9 | element 1 |
| 2 | 19.156 | 3.08 | 1.6968 / 55.53 | element 2 |
| 3 | 410.928 | d3 | air |  |
| 4 | 119.057 | 0.5 | 1.883 / 40.76 | element 3 |
| 5 | 7.639 | 3.8 | air |  |
| 6 | -24.997 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 54.868 | 0.2 | air |  |
| 8 | 15.504 | 1.4 | 1.92286 / 18.9 | element 5 |
| 9 | 53.275 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.577 | 1.51 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -49.185 | 0.1 | air | asphere |
| 13 | 8.243 | 1.97 | 1.883 / 40.76 | element 7 |
| 14 | 105.591 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 4.721 | d15 | air |  |
| 16 | 11.79 | 1.5 | 1.52542 / 55.78 | element 9, asphere |
| 17 | 107.953 | d17 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.49352E-05 | -1.76219E-06 | 4.15814E-08 | -7.50001E-10 |
| 11 | 0 | -1.74611E-04 | -8.0758E-07 | 9.33392E-08 | 0 |
| 12 | 0 | 7.53822E-05 | 6.28749E-07 | 1.02456E-07 | 0 |
| 16 | 0 | -1.6491E-04 | 1.37895E-07 | 1.17931E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 11.83 | mm | 0.0473 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 23.42 | mm | 0.0937 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
