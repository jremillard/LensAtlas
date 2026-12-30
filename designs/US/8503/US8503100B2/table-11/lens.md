# Zoom lens, 11 elements, 4.44 to 65.79 mm, f/3.29 to 5.99

- lens: US8503100B2/table-11
- source: US8503100B2
- example: TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.44 to 65.79
- f_number: 3.29 to 5.99
- half_field_deg: 41.28 to 3.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 11 elements
and 4 aspheric surfaces. The focal length is 4.44 to 65.79 mm at f/3.29 to 5.99, with a half field
of 41.28 to 3.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.44 | 3.29 | 41.28 | 0.4 | 18.246 | 4.393 | 4.893 |
| 2 | 17.41 | 4.48 | 12.33 | 11.819 | 6.155 | 2.899 | 12.159 |
| 3 | 65.79 | 5.99 | 3.31 | 19.568 | 1.331 | 23.514 | 2.707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.557 | 0.9 | 1.90366 / 31.32 | element 1 |
| 2 | 20.658 | 3.412 | 1.49700 / 81.61 | element 2 |
| 3 | 197.613 | 0.1 | air |  |
| 4 | 21.399 | 2.803 | 1.59282 / 68.63 | element 3 |
| 5 | 136.038 | d5 | air |  |
| 6 | 81.895 | 0.57 | 1.88300 / 40.81 | element 4 |
| 7 | 5.339 | 2.887 | air |  |
| 8 | -19.894 | 0.57 | 1.80420 / 46.50 | element 5 |
| 9 | 19.894 | 0.347 | air |  |
| 10 | 12.060 | 1.401 | 1.94595 / 17.98 | element 6 |
| 11 | 84.737 | d11 | air |  |
| 12 | infinity | 0.417 | air | stop |
| 13 | 6.041 | 1.732 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -33.182 | 0.254 | air | asphere |
| 15 | 6.122 | 1.747 | 1.48749 / 70.44 | element 8 |
| 16 | -10.619 | 0.42 | 1.83400 / 37.35 | element 9 |
| 17 | 4.908 | 0.564 | air |  |
| 18 | 46.461 | 0.9 | 1.48749 / 70.44 | element 10 |
| 19 | -9.678 | d19 | air |  |
| 20 | 15.156 | 1.65 | 1.58313 / 59.46 | element 11, asphere |
| 21 | 33.945 | d21 | air | asphere |
| 22 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 23 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.2022 | -9.58566E-04 | -4.13376E-05 | -6.57337E-07 | -2.46907E-07 |
| 14 | 0 | 1.51758E-05 | 1.81944E-06 | -2.72186E-06 | 7.9642E-08 |
| 20 | 0 | -1.77361E-04 | -7.79975E-06 | 8.58112E-07 | -1.18847E-08 |
| 21 | 0 | -2.178E-04 | -8.20042E-06 | 6.93812E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.44 | mm | 0.0178 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8 | mm | 0.0368 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 17.41 | mm | 0.0696 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8 | mm | 0.0421 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 65.79 | mm | 0.263 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8 | mm | 0.0621 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
