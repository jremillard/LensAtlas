# Zoom lens, 12 elements, 5 to 47.52 mm, f/3.13 to 6.5

- lens: US8928989B2/example-8
- source: US8928989B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 47.52
- f_number: 3.13 to 6.5
- half_field_deg: 37.78 to 4.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 5 to 47.52 mm at
f/3.13 to 6.5, with a half field of 37.78 to 4.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d23 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.13 | 37.78 | 0.93 | 5.28 | 15.44 | 0.81 | 5.78 | 8.39 | 0.501297 |
| 2 | 23.92 | 5.63 | 9.2 | 13.11 | 1.26 | 3.48 | 12.76 | 10.67 | 3.5 | 0.522565 |
| 3 | 47.52 | 6.5 | 4.66 | 19.89 | 0.94 | 0.61 | 15.63 | 11.74 | 2.43 | 0.503619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.161 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.199 | 3.7 | 1.59282 / 68.6 | element 2 |
| 3 | 66.122 | 0.12 | air |  |
| 4 | 26.833 | 2.3 | 1.7725 / 49.6 | element 3 |
| 5 | 86.631 | d5 | air |  |
| 6 | 137.406 | 1.2 | 1.84954 / 40.1 | element 4 |
| 7 | 6.131 | 3.94 | air | asphere |
| 8 | -11.824 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 30.577 | 0.16 | air |  |
| 10 | 19.283 | 2.3 | 1.92286 / 18.9 | element 6 |
| 11 | -28.205 | d11 | air |  |
| 12 | infinity | 9 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.907 | 2.4 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -38.154 | 1.15 | air |  |
| 16 | infinity | 1.15 | air | stop |
| 17 | 13.574 | 0.7 | 1.84666 / 23.9 | element 8 |
| 18 | 8.31 | 1.12 | air |  |
| 19 | 17.051 | 3.5 | 1.48749 / 70.2 | element 9 |
| 20 | -8.599 | 0.7 | 1.883 / 40.8 | element 10 |
| 21 | -14.337 | d21 | air |  |
| 22 | -60.527 | 0.8 | 1.60311 / 60.6 | element 11 |
| 23 | 11.688 | d23 | air |  |
| 24 | 13.713 | 4.3 | 1.48749 / 70.2 | element 12, asphere |
| 25 | -14.526 | d25 | air |  |
| 26 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -9.39007E-05 | -2.4795E-06 | 3.06773E-08 | -3.95563E-09 |
| 14 | -0.0717496 | -1.30618E-04 | -1.93409E-07 | -3.8867E-08 | 0 |
| 24 | 0 | -1.02776E-04 | -3.84889E-07 | -3.46352E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 23.92 | mm | 0.0957 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 47.52 | mm | 0.19 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
