# Zoom lens, 8 elements, 2.18 to 9.4 mm, f/1.92 to 9.53

- lens: US10012823B2/table-1
- source: US10012823B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.18 to 9.4
- f_number: 1.92 to 9.53
- half_field_deg: 45.6 to 9.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.18 to 9.4 mm
at f/1.92 to 9.53, with a half field of 45.6 to 9.53 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.18 | 1.92 | 45.6 | 0.75 | 12.17 | 1.5 | 2.25844 |
| 2 | 6.17 | 45.6 | 14.4 | 6.73 | 3.56 | 4.13 | 2.26598 |
| 3 | 9.4 | 9.53 | 9.53 | 6.67 | 0.99 | 6.77 | 2.26811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.446 | 1.5 | 1.48749 / 70.2 | element 1 |
| 2 | -86.687 | d2 | air |  |
| 3 | -25.107 | 0.4 | 1.90043 / 37.4 | element 2 |
| 4 | 4.734 | 1.88 | air |  |
| 5 | -6.754 | 0.4 | 1.69895 / 30.1 | element 3 |
| 6 | 51.104 | 0.15 | air |  |
| 7 | 19 | 0.97 | 1.95906 / 17.5 | element 4 |
| 8 | -17.524 | d8 | air |  |
| 9 | infinity | -0.35 | air | stop |
| 10 | 4.204 | 1.97 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -12.307 | 0.15 | air | asphere |
| 12 | 7.707 | 1.51 | 1.80400 / 46.6 | element 6 |
| 13 | -16.8 | 0.4 | 1.90366 / 31.3 | element 7 |
| 14 | 3.31 | 0.91 | air |  |
| 15 | 5.599 | 1.42 | 1.49700 / 81.5 | element 8 |
| 16 | -6.979 | d16 | air |  |
| 17 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -1.55023E-03 | -5.03207E-05 | 5.29481E-06 | -5.55677E-07 | -8.06402E-09 |
| 11 | 0 | 1.41613E-03 | -4.31609E-05 | 7.08586E-06 | -5.73409E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.18 | mm | 0.0103 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.6 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.17 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.4 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.4 | mm | 0.0637 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.53 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
