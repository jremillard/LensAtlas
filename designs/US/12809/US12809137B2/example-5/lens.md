# Zoom lens, 8 elements, 12.36 to 25.95 mm, f/5.11 to 6.72

- lens: US12809137B2/example-5
- source: US12809137B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 25.95
- f_number: 5.11 to 6.72
- half_field_deg: 53.5 to 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 8 elements and 6 aspheric surfaces. The focal length is 12.36 to 25.95 mm
at f/5.11 to 6.72, with a half field of 53.5 to 27.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 5.11 | 53.5 | 25.21 | 14.14 | 1.36 | 17.13 |
| 2 | 17.48 | 5.76 | 39.8 | 13.22 | 11.77 | 3.77 | 21.69 |
| 3 | 25.95 | 6.72 | 27.6 | 3.05 | 9.97 | 10.55 | 22.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.9272 | 0.9998 | 1.755 / 52.32 | element 1 |
| 2 | 15.0602 | 7.021 | air |  |
| 3 | 254.7104 | 2.5 | 1.54436 / 56.03 | element 2, asphere |
| 4 | 13.8159 | 1.7827 | air | asphere |
| 5 | 21.8371 | 2.309 | 1.95906 / 17.47 | element 3 |
| 6 | 33.4734 | d6 | air |  |
| 7 | 10.3948 | 1.6036 | 1.66121 / 20.35 | element 4, asphere |
| 8 | 18.2077 | 1.2913 | air | asphere |
| 9 | 34.1509 | 0.4938 | 2.00272 / 19.32 | element 5 |
| 10 | 11.8031 | 0.3508 | air |  |
| 11 | 18.4388 | 2.0135 | 1.72916 / 54.68 | element 6 |
| 12 | -29.0621 | 3.1669 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 77.0127 | 3.2501 | 1.43875 / 94.66 | element 7 |
| 15 | -15.6899 | d15 | air |  |
| 16 | -25.2836 | 3 | 1.54436 / 56.03 | element 8, asphere |
| 17 | -264.3575 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.6033378E-05 | -2.1999331E-07 | 4.8822084E-10 | -1.0589209E-12 | 1.4071535E-15 |
| 4 | 0 | 6.6795711E-06 | -3.6427945E-07 | -3.2165712E-10 | -5.4220809E-12 | 3.9724374E-15 |
| 7 | 0 | 1.4050995E-05 | 7.4115657E-07 | -1.7581017E-08 | 8.7649421E-10 | 0 |
| 8 | 0 | 5.6135431E-05 | 4.2733355E-07 | 1.2037813E-08 | 3.1110738E-10 | 0 |
| 16 | 0 | 3.9122941E-05 | 1.0989111E-06 | -3.8622431E-08 | 4.6690187E-10 | -2.4619952E-12 |
| 17 | 0 | 1.1591373E-04 | 6.0773125E-07 | -1.3493986E-08 | 1.0966094E-10 | -4.8517534E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.13 | mm | 0.0685 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 17.48 | mm | 0.0699 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.69 | mm | 0.0868 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 25.95 | mm | 0.104 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.58 | mm | 0.0903 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
