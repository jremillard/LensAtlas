# Zoom lens, 11 elements, 5.15 to 14.68 mm, f/1.2 to 2.4

- lens: US8488254B2/table-1
- source: US8488254B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.68
- f_number: 1.2 to 2.4
- half_field_deg: 42.06 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens optical system and image
pickup apparatus having the same". It has 11 elements and 9 aspheric surfaces. The focal length is
5.15 to 14.68 mm at f/1.2 to 2.4, with a half field of 42.06 to 17.75 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 1.2 | 42.06 | 0.861 | 15.237 | 4.731 | 1.886 |
| 2 | 8.76 | 1.8 | 29.19 | 5.083 | 5.748 | 7.043 | 2.645 |
| 3 | 14.68 | 2.4 | 17.75 | 11.023 | 0.7 | 11.271 | 2.517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.179 | 0.7 | 2.00272 / 19.32 | element 1 |
| 2 | 28.942 | 3.585 | 1.91082 / 35.25 | element 2 |
| 3 | 500 | d3 | air |  |
| 4 | 240.007 | 0.7 | 1.85066 / 40.43 | element 3, asphere |
| 5 | 7.594 | 4.501 | air | asphere |
| 6 | -21.19 | 0.5 | 1.48749 / 70.44 | element 4 |
| 7 | 300 | 0.567 | air |  |
| 8 | 19.56 | 1.732 | 2.09884 / 16.75 | element 5, asphere |
| 9 | 40.71 | d9 | air | asphere |
| 10 | 9.375 | 2.774 | 1.8047 / 40.95 | element 6, asphere |
| 11 | -49.53 | 0.1 | air | asphere |
| 12 | 12.719 | 2.202 | 1.8042 / 46.5 | element 7 |
| 13 | -30.702 | 0.35 | 1.76182 / 26.61 | element 8 |
| 14 | 5.799 | 1.5 | air |  |
| 15 | infinity | 0.893 | air | stop |
| 16 | -16.832 | 0.5 | 1.68893 / 31.16 | element 9, asphere |
| 17 | 6.645 | 3.014 | 1.7725 / 49.62 | element 10 |
| 18 | -10.845 | d18 | air |  |
| 19 | 11.663 | 1.742 | 1.85135 / 40.1 | element 11, asphere |
| 20 | 21.819 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 | prism, filter or cover glass |
| 22 | infinity | 0.3 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 | prism, filter or cover glass |
| 24 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | -4.0378E-05 | 8.607E-07 | -8.74924E-09 | 3.09381E-11 |
| 5 | -0.331132 | -7.537E-05 | 5.36579E-07 | 1.17898E-08 | 0 |
| 8 | -0.34953 | -5.47999E-05 | -7.47755E-07 | 0 | 0 |
| 9 | -5.098141 | -3.99757E-05 | -9.57936E-07 | -2.10224E-09 | 0 |
| 10 | -0.272212 | -8.04629E-05 | 5.21057E-07 | -4.57614E-09 | 0 |
| 11 | -29.881718 | 1.12015E-04 | -6.87962E-08 | -9.30535E-09 | 8.36742E-11 |
| 16 | 0.361971 | -2.43152E-04 | -8.73983E-06 | -1.03646E-08 | 0 |
| 19 | 1.332029 | 1.73582E-04 | -3.21943E-06 | 0 | 0 |
| 20 | -1 | 3.51212E-04 | -6.15455E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.0111 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.76 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 14.68 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.00956 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
