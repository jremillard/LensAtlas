# Zoom lens, 12 elements, 7.01 to 66.05 mm, f/3.1 to 5.29

- lens: US8179608B2/example-3
- source: US8179608B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.01 to 66.05
- f_number: 3.1 to 5.29
- half_field_deg: 28.93 to 3.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 7.01 to 66.05
mm at f/3.1 to 5.29, with a half field of 28.93 to 3.36 degrees. The table gives 3 positions.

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
| 1 | 7.01 | 3.1 | 28.93 | 0.8 | 9.9 | 17.38 | 6.09 | 6.25 |
| 2 | 16.03 | 3.87 | 13.59 | 6.01 | 4.41 | 9.47 | 11.4 | 8.84 |
| 3 | 66.05 | 5.29 | 3.36 | 13.95 | 0.81 | 1.3 | 24.22 | 4.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.692 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 24.453 | 3.65 | 1.59201 / 67 | element 2 |
| 3 | -314.042 | 0.08 | air |  |
| 4 | 22.322 | 2.97 | 1.7725 / 49.6 | element 3 |
| 5 | 92.104 | d5 | air |  |
| 6 | 996.194 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 8.237 | 3.2 | air |  |
| 8 | -18.437 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 29.095 | 0.05 | air | asphere |
| 10 | 17.97 | 1.59 | 1.94595 / 18 | element 6 |
| 11 | -770.652 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.589 | 3.12 | 1.58913 / 61.1 | element 7, asphere |
| 15 | -32.045 | 0.28 | air |  |
| 16 | -42.744 | 0.55 | 1.7495 / 35.3 | element 8 |
| 17 | 13.097 | 1.68 | air |  |
| 18 | infinity | 2.47 | air | stop |
| 19 | 11.489 | 2.84 | 1.497002 / 81.6 | element 9, asphere |
| 20 | -49.234 | 3.95 | air |  |
| 21 | -6.447 | 0.75 | 1.7432 / 49.3 | element 10 |
| 22 | -10.771 | d22 | air |  |
| 23 | 17.283 | 3.3 | 1.6935 / 53.2 | element 11, asphere |
| 24 | -37.586 | 0.6 | 1.84666 / 23.9 | element 12 |
| 25 | -7541.539 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.05465 | -1.04012E-05 | -2.08392E-07 | 1.71915E-08 | -2.3109E-10 |
| 14 | -0.314719 | -3.46263E-05 | -5.27233E-07 | -5.05083E-09 | 0 |
| 19 | -0.494445 | -6.46254E-05 | 1.87297E-06 | -8.20531E-08 | 2.59845E-09 |
| 23 | -2.85212 | 7.06178E-05 | 1.90757E-07 | -3.71326E-09 | 5.53717E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.01 | mm | 0.028 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.25 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 16.03 | mm | 0.0641 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.84 | mm | 0.0354 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 66.05 | mm | 0.264 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.18 | mm | 0.033 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.23584): printed BF 4.18 at tele; the rounded table's
  paraxial focus is 4.236.
