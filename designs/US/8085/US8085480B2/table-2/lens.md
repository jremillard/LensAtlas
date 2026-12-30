# Zoom lens, 9 elements, 4.14 to 38.8 mm, f/3.33 to 6.05

- lens: US8085480B2/table-2
- source: US8085480B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 38.8
- f_number: 3.33 to 6.05
- half_field_deg: 41.21 to 5.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 4 aspheric surfaces. The focal length is 4.14 to 38.8 mm at f/3.33 to 6.05, with a half field of
41.21 to 5.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 3.33 | 41.21 | 0.3 | 13.7 | 4.444 | 2.798 |
| 2 | 15.87 | 4.54 | 12.86 | 9.334 | 2.344 | 4.682 | 7.431 |
| 3 | 38.8 | 6.05 | 5.34 | 15.386 | 0.37 | 15.039 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.806 | 0.5 | 1.84666 / 23.78 | element 1 |
| 2 | 36.418 | 0.1 | air |  |
| 3 | 14.593 | 3.2 | 1.61881 / 63.86 | element 2, asphere |
| 4 | -94.041 | d4 | air | asphere |
| 5 | 34.102 | 0.4 | 1.91082 / 35.25 | element 3 |
| 6 | 4.830 | 2.604 | air |  |
| 7 | -35.946 | 0.4 | 1.61800 / 63.40 | element 4 |
| 8 | 9.689 | 0.1 | air |  |
| 9 | 7.925 | 1.324 | 2.00272 / 19.32 | element 5 |
| 10 | 23.377 | d10 | air |  |
| 11 | 5.322 | 1.465 | 1.60606 / 55.30 | element 6, asphere |
| 12 | -16.652 | 0.1 | air |  |
| 13 | 6.399 | 1.414 | 1.69680 / 55.46 | element 7 |
| 14 | -8.225 | 0.35 | 1.69895 / 30.05 | element 8 |
| 15 | 3.348 | d15 | air |  |
| 16 | 9.683 | 1.546 | 1.55332 / 71.68 | element 9, asphere |
| 17 | 135.313 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 19 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.74363E-05 | -6.46144E-08 | 0 |
| 4 | 0 | 1.79995E-05 | 0 | 0 |
| 11 | -0.7075 | -4.47347E-04 | -1.18516E-05 | -5.77305E-07 |
| 16 | 0 | -1.52099E-04 | 1.44511E-05 | -2.74463E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.029 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.87 | mm | 0.0635 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.0194 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: on the image side of the third lens group. No distance is
  printed, so the last face of that group is used.
