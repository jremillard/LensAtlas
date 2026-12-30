# Zoom lens, 7 elements, 4.2 to 12.19 mm, f/2.87 to 5.55

- lens: US8526119B2/table-14
- source: US8526119B2
- example: TABLE-US-00014 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 12.19
- f_number: 2.87 to 5.55
- half_field_deg: 37.62 to 13.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 4.2 to 12.19 mm at f/2.87 to 5.55, with a half field of
37.62 to 13.92 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 2.87 | 37.62 | 0.816 | 9.133 | 3.848 | 0.95183 |
| 2 | 7.99 | 4.29 | 20.79 | 3.275 | 2.196 | 8.326 | 0.97992 |
| 3 | 12.19 | 5.55 | 13.92 | 0.716 | 0.793 | 12.288 | 1.00612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.616 | 0.55 | 1.83481 / 42.72 | element 1 |
| 2 | 11.433 | 1.36 | air |  |
| 3 | infinity | 7.5 | 1.90366 / 31.32 | prism, filter or cover glass |
| 4 | infinity | d4 | air |  |
| 5 | 37.224 | 0.761 | 1.83441 / 37.28 | element 2, asphere |
| 6 | 4.893 | 1.155 | air | asphere |
| 7 | 8.317 | 1.371 | 1.84666 / 23.78 | element 3 |
| 8 | 56.394 | d8 | air |  |
| 9 | 4.411 | 1.903 | 1.49710 / 81.56 | element 4, asphere |
| 10 | -10.380 | 0.1 | air | asphere |
| 11 | 4.644 | 1.8 | 1.83481 / 42.72 | element 5 |
| 12 | -6.372 | 0.52 | 1.90366 / 31.32 | element 6 |
| 13 | 2.489 | d13 | air |  |
| 14 | 26.143 | 1.73 | 1.49710 / 81.56 | element 7, asphere |
| 15 | -7.115 | 0.78 | air |  |
| 16 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.13741E-03 | 7.61474E-05 | 2.51338E-06 | -2.2174E-07 |
| 6 | 0 | -1.95393E-03 | 3.17909E-05 | 1.20133E-05 | -8.0903E-07 |
| 9 | 0 | -1.09968E-03 | 5.84662E-05 | -1.68925E-05 | 3.22528E-06 |
| 10 | 0 | 9.72533E-04 | 1.28067E-04 | -2.56947E-05 | 5.07878E-06 |
| 14 | 0 | -1.46002E-03 | 9.99789E-05 | -8.49354E-06 | 2.84345E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.0184 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 12.19 | mm | 0.0488 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: on the image side of the third lens group. No distance is
  printed, so the last face of that group is used.
- The table prints 0.9 for the last distance, behind the cover glass. The calculated foci lie 0.05
  to 0.11 mm behind it, so the calculated ones are used here.
