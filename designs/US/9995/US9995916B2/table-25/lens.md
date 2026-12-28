# Zoom lens, 15 elements, 8.248 to 232.475 mm, f/1.44 to 4.84

- lens: US9995916B2/table-25
- source: US9995916B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.248 to 232.475
- f_number: 1.44 to 4.84
- half_field_deg: 34.39 to 1.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Variable magnification optical system and image
pickup apparatus". It has 15 elements and 6 aspheric surfaces. The focal length is 8.248 to 232.475
mm at f/1.44 to 4.84, with a half field of 34.39 to 1.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.248 | 1.44 | 34.393 | 1 | 49.92 | 20.407 | 5.027 | 3.546 |
| 2 | 45.003 | 3.5 | 6.725 | 30.715 | 20.205 | 7.286 | 7.103 | 14.591 |
| 3 | 232.475 | 4.84 | 1.317 | 48.694 | 2.226 | 5.262 | 2 | 21.719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.064 | 2 | 2.001 / 29.13 | element 1 |
| 2 | 58.681 | 6.668 | 1.497 / 81.61 | element 2 |
| 3 | 3655.953 | 0.2 | air |  |
| 4 | 57.616 | 5.585 | 1.497 / 81.61 | element 3 |
| 5 | 311.21 | 0.2 | air |  |
| 6 | 69.678 | 3.505 | 1.7292 / 54.67 | element 4 |
| 7 | 139.139 | d7 | air |  |
| 8 | 107.306 | 1.2 | 2.001 / 29.13 | element 5 |
| 9 | 14.458 | 5.983 | air |  |
| 10 | -40.267 | 1 | 1.7292 / 54.67 | element 6 |
| 11 | 53.086 | 0.3 | air |  |
| 12 | 26.119 | 5.007 | 1.9459 / 17.98 | element 7 |
| 13 | -36.904 | 0.3 | air |  |
| 14 | -30.984 | 1 | 2.001 / 29.13 | element 8 |
| 15 | 68.86 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 21.95 | 4.087 | 1.4971 / 81.56 | element 9, asphere |
| 18 | 56.1 | d18 | air | asphere |
| 19 | 21.853 | 6.943 | 1.5831 / 59.46 | element 10, asphere |
| 20 | -70.247 | 0.2 | air | asphere |
| 21 | 29.801 | 1.5 | 2.001 / 29.13 | element 11 |
| 22 | 13.238 | 9.146 | 1.497 / 81.61 | element 12 |
| 23 | -31.38 | d23 | air |  |
| 24 | 143.091 | 2.915 | 1.9212 / 23.96 | element 13 |
| 25 | -16.277 | 1 | 1.9108 / 35.25 | element 14 |
| 26 | 14.975 | d26 | air |  |
| 27 | -100 | 2.707 | 1.4971 / 81.56 | element 15, asphere |
| 28 | -18.672 | 4 | air | asphere |
| 29 | infinity | 2.654 | 1.5168 / 64.2 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.44395 | -3.7553E-06 | 1.6776E-09 | -1.1755E-11 | -4.7616E-13 |
| 18 | -0.90227 | 6.0989E-06 | 1.4081E-08 | -1.1203E-10 | -2.1786E-13 |
| 19 | -1.0198 | 3.3559E-06 | 2.4007E-08 | 6.7834E-11 | -3.6724E-13 |
| 20 | -2.8358 | 2.5316E-05 | -1.1141E-08 | 1.0551E-11 | -3.0114E-13 |
| 27 | 5.4465 | -2.941E-04 | 1.6163E-06 | -1.0374E-07 | 8.4616E-16 |
| 28 | -10 | -4.3502E-04 | 3.9455E-06 | -1.0391E-07 | 7.5032E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.248 | mm | 0.033 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 45.003 | mm | 0.18 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 232.475 | mm | 0.93 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
