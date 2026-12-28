# Zoom lens, 12 elements, 7.2 to 71.01 mm, f/3.1 to 5.56

- lens: US8179608B2/example-5
- source: US8179608B2
- example: Numerical Example 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 71.01
- f_number: 3.1 to 5.56
- half_field_deg: 28.29 to 3.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 7.2 to 71.01 mm
at f/3.1 to 5.56, with a half field of 28.29 to 3.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.1 | 28.29 | 0.89 | 4.95 | 17.56 | 4.95 | 7.13 |
| 2 | 11.77 | 3.56 | 18.23 | 3.21 | 2.47 | 12.19 | 8.13 | 9.29 |
| 3 | 71.01 | 5.56 | 3.12 | 11.45 | 0.81 | 1.3 | 24.33 | 3.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.929 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 22.5 | 4.17 | 1.59201 / 67 | element 2 |
| 3 | -117.92 | 0.08 | air |  |
| 4 | 18.978 | 3.29 | 1.7725 / 49.6 | element 3 |
| 5 | 74.348 | d5 | air |  |
| 6 | -498.733 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 7.938 | 2.81 | air |  |
| 8 | -14.878 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 19.752 | 0.25 | air | asphere |
| 10 | 16.652 | 1.54 | 1.94595 / 18 | element 6 |
| 11 | -121.1 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.607 | 3.04 | 1.58913 / 61.1 | element 7, asphere |
| 15 | -49.525 | 0.27 | air |  |
| 16 | -121.025 | 0.55 | 1.8061 / 33.3 | element 8 |
| 17 | 13.127 | 1.68 | air |  |
| 18 | infinity | 1.17 | air | stop |
| 19 | 12.568 | 2.76 | 1.497002 / 81.6 | element 9, asphere |
| 20 | -42.076 | 5.77 | air |  |
| 21 | -6.007 | 0.75 | 1.7432 / 49.3 | element 10 |
| 22 | -9.612 | d22 | air |  |
| 23 | 20.145 | 3.03 | 1.6935 / 53.2 | element 11, asphere |
| 24 | -17.946 | 0.6 | 1.84666 / 23.9 | element 12 |
| 25 | -41.013 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.0442 | -2.74642E-05 | -5.52019E-07 | 5.08695E-08 | -8.09891E-10 |
| 14 | -0.336757 | -4.19316E-05 | -8.29043E-07 | 1.91167E-10 | 0 |
| 19 | -0.737139 | -8.5852E-05 | 3.73678E-06 | -2.43327E-07 | 7.09292E-09 |
| 23 | -4.08726 | 7.05771E-05 | -4.11534E-07 | 1.38957E-08 | -2.28389E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.13 | mm | 0.0285 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 11.77 | mm | 0.0471 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.29 | mm | 0.0372 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 71.01 | mm | 0.284 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.99 | mm | 0.0355 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 3.91273): printed BF 3.99 at tele; the rounded table's
  paraxial focus is 3.913.
