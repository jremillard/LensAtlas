# Zoom lens, 13 elements, 6.69 to 63.04 mm, f/3.1 to 5.64

- lens: US8179608B2/example-1
- source: US8179608B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 63.04
- f_number: 3.1 to 5.64
- half_field_deg: 30.08 to 3.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 6.69 to 63.04
mm at f/3.1 to 5.64, with a half field of 30.08 to 3.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 3.1 | 30.08 | 0.74 | 9.84 | 14.28 | 9.74 | 4.6 |
| 2 | 17.67 | 3.88 | 12.37 | 7.15 | 4.32 | 4.87 | 13.6 | 10.16 |
| 3 | 63.04 | 5.64 | 3.52 | 15.28 | 0.81 | 0.5 | 24.11 | 4.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.277 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 22.5 | 3.68 | 1.59201 / 67 | element 2 |
| 3 | 331.179 | 0.08 | air |  |
| 4 | 22.316 | 3.01 | 1.7725 / 49.6 | element 3 |
| 5 | 87.317 | d5 | air |  |
| 6 | 237.841 | 1 | 1.84862 / 40 | element 4 |
| 7 | 7.366 | 3.22 | air | asphere |
| 8 | -16.992 | 0.75 | 1.7725 / 49.6 | element 5 |
| 9 | 26.851 | 0.05 | air |  |
| 10 | 16.206 | 1.59 | 1.94595 / 18 | element 6 |
| 11 | -893.871 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | -35.429 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -61.631 | d15 | air |  |
| 16 | 7.87 | 3.04 | 1.58913 / 61.1 | element 8, asphere |
| 17 | -32.01 | 0.16 | air |  |
| 18 | -161.853 | 0.55 | 1.8061 / 33.3 | element 9 |
| 19 | 13.438 | 1.72 | air |  |
| 20 | infinity | 4.11 | air | stop |
| 21 | 11.385 | 2.95 | 1.497002 / 81.6 | element 10, asphere |
| 22 | -41.23 | 2.73 | air |  |
| 23 | -7.583 | 0.55 | 1.7432 / 49.3 | element 11 |
| 24 | -12.362 | d24 | air |  |
| 25 | 22.329 | 2.49 | 1.6935 / 53.2 | element 12, asphere |
| 26 | -45.027 | 0.55 | 1.84666 / 23.9 | element 13 |
| 27 | -10000 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0196634 | 6.95999E-06 | -7.39743E-08 | 1.55845E-08 | 4.9266E-10 |
| 16 | -0.41265 | -5.17406E-05 | -7.18644E-07 | -6.23045E-10 | 0 |
| 21 | -0.405809 | -5.39304E-05 | 1.49263E-06 | -4.1495E-08 | 1.7716E-09 |
| 25 | 0.73269 | 5.83938E-06 | -8.36645E-07 | 3.72222E-08 | -5.21415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.67 | mm | 0.0707 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.16 | mm | 0.0406 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 63.04 | mm | 0.252 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.03 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
