# Zoom lens, 9 elements, 4.76 to 45.9 mm, f/3.29 to 5.99

- lens: US8085480B2/table-1
- source: US8085480B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 45.9
- f_number: 3.29 to 5.99
- half_field_deg: 37.1 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 6 aspheric surfaces. The focal length is 4.76 to 45.9 mm at f/3.29 to 5.99, with a half field of
37.1 to 4.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.29 | 37.1 | 0.363 | 16.345 | 4.303 | 3.387 |
| 2 | 18.7 | 4.61 | 10.73 | 7.382 | 2.712 | 3.298 | 9.613 |
| 3 | 45.9 | 5.99 | 4.4 | 10.541 | 0.635 | 21.78 | 2.505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.375 | 0.95 | 1.92286 / 20.88 | element 1 |
| 2 | 20.154 | 0.12 | air |  |
| 3 | 13.033 | 3.198 | 1.59201 / 67.02 | element 2, asphere |
| 4 | -100.291 | d4 | air | asphere |
| 5 | 192.186 | 0.5 | 1.88300 / 40.81 | element 3 |
| 6 | 5.640 | 2.55 | air |  |
| 7 | -23.403 | 0.5 | 1.77250 / 49.62 | element 4 |
| 8 | 23.403 | 0.219 | air |  |
| 9 | 11.331 | 1.276 | 1.94595 / 17.98 | element 5 |
| 10 | 44.154 | d10 | air |  |
| 11 | 5.629 | 1.61 | 1.59201 / 67.02 | element 6, asphere |
| 12 | -22.732 | 0.1 | air | asphere |
| 13 | 6.613 | 1.621 | 1.59282 / 68.62 | element 7 |
| 14 | -6.953 | 0.4 | 1.60342 / 38.01 | element 8 |
| 15 | 3.448 | 0.863 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.582 | 1.571 | 1.51470 / 63.80 | element 9, asphere |
| 18 | -66.936 | d18 | air | asphere |
| 19 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 20 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.25762E-06 | -4.18657E-07 | 4.19749E-09 | -3.21999E-11 |
| 4 | 0 | 4.71092E-05 | -7.07099E-07 | 9.7566E-09 | -6.16666E-11 |
| 11 | 1.0675 | -1.29439E-03 | -4.77166E-05 | -1.69266E-06 | -5.70579E-08 |
| 12 | 0 | 2.74998E-04 | -1.41239E-07 | -9.33054E-07 | 2.24465E-07 |
| 17 | 0 | 8.37015E-05 | -4.18807E-05 | 3.47417E-06 | -7.69845E-08 |
| 18 | 0 | 1.70356E-04 | -7.16715E-05 | 5.54312E-06 | -1.25037E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.032 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18.7 | mm | 0.0748 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.0372 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 45.9 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: on the image side of the third lens group.
