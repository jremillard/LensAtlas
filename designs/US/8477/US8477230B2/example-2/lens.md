# Zoom lens, 6 elements, 6.27 to 30.4 mm, f/2.45 to 6.83

- lens: US8477230B2/example-2
- source: US8477230B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.27 to 30.4
- f_number: 2.45 to 6.83
- half_field_deg: 35.02 to 7.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length
is 6.27 to 30.4 mm at f/2.45 to 6.83, with a half field of 35.02 to 7.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.27 | 2.45 | 35.015 | 14.91 | 2.16 | 2.94 |
| 2 | 13.6 | 3.84 | 15.12 | 5.36 | 8.92 | 2 |
| 3 | 30.4 | 6.83 | 7.15 | 0.3 | 20.68 | 0.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.946 | 0.7 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 10.738 | 0.76 | 1.63494 / 23.22 | element 2 |
| 3 | 40.183 | d3 | air | asphere |
| 4 | infinity | -0.2 | air | stop |
| 5 | 5.417 | 1.57 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -11.069 | 0.1 | air | asphere |
| 7 | 15.682 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | 5.695 | 1.53 | 1.6935 / 53.21 | element 5 |
| 9 | 3.162 | d9 | air | asphere |
| 10 | -61.542 | 2.49 | 1.52542 / 55.78 | element 6 |
| 11 | -6.128 | d11 | air | asphere |
| 12 | infinity | 0.6 | 1.52542 / 55.78 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | -0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -5.139 | 1.16427E-04 | -1.2894E-06 | 0 |
| 3 | 0 | 3.36449E-04 | -1.77161E-06 | 0 |
| 5 | -1.51 | 5.19673E-04 | 3.42006E-05 | -3.21256E-06 |
| 6 | 0 | 2.23013E-03 | -9.84966E-05 | 1.17518E-06 |
| 9 | -0.745 | -1.35331E-03 | 3.34481E-04 | 2.58848E-06 |
| 11 | -0.745 | 1.15198E-03 | -2.92821E-05 | 3.79516E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.27 | mm | 0.0251 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.6 | mm | 0.0544 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 30.4 | mm | 0.122 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
