# Zoom lens, 8 elements, 2.19 to 8.79 mm, f/1.87 to 10.1

- lens: US10012823B2/table-2
- source: US10012823B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.19 to 8.79
- f_number: 1.87 to 10.1
- half_field_deg: 44.1 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.19 to 8.79 mm
at f/1.87 to 10.1, with a half field of 44.1 to 10.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.19 | 1.87 | 44.1 | 0.49 | 7.96 | 4.12 | 2 | 1.39589 |
| 2 | 5.66 | 44.1 | 15.5 | 6.65 | 1.8 | 2.12 | 4 | 1.40233 |
| 3 | 8.79 | 10.1 | 10.1 | 7.46 | 0.99 | 0.12 | 6 | 1.40459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.144 | 1.63 | 1.48749 / 70.2 | element 1 |
| 2 | -98.375 | d2 | air |  |
| 3 | -52.374 | 0.4 | 1.72825 / 28.5 | element 2 |
| 4 | 3.958 | 1.9 | air |  |
| 5 | -6.767 | 0.4 | 1.60311 / 60.6 | element 3 |
| 6 | 27.157 | 0.29 | air |  |
| 7 | 14.121 | 0.98 | 1.95906 / 17.5 | element 4 |
| 8 | -43.909 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 4.282 | 2.23 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -10.588 | 0.15 | air | asphere |
| 12 | 6.209 | 1.29 | 1.69680 / 55.5 | element 6 |
| 13 | -25.91 | 0.4 | 1.90366 / 31.3 | element 7 |
| 14 | 3.358 | 0.81 | air |  |
| 15 | 6.084 | 1.56 | 1.49700 / 81.5 | element 8 |
| 16 | -7.195 | d16 | air |  |
| 17 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -1.52668E-03 | -2.88651E-05 | 6.86983E-07 | -3.1513E-08 | -1.68919E-08 |
| 11 | 0 | 1.50995E-03 | -3.93642E-05 | 6.11169E-06 | -3.77849E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.19 | mm | 0.00876 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.1 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.66 | mm | 0.0226 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 8.79 | mm | 0.0352 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.1 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
