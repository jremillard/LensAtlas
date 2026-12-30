# Zoom lens, 17 elements, 18.5398 to 194.932 mm, f/3.6232 to 6.3201

- lens: US9030754B2/table-4
- source: US9030754B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5398 to 194.932
- f_number: 3.6232 to 6.3201
- half_field_deg: 39.0021 to 4.1752
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.5398 to 194.932 mm at f/3.6232 to 6.3201, with a half field of
39.0021 to 4.1752 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5398 | 3.6232 | 39.0021 | 1.737 | 27.1439 | 7.7166 | 43.6507 |
| 2 | 60.1148 | 5.2074 | 13.21 | 25.4245 | 11.1512 | 2.0802 | 77.3929 |
| 3 | 194.932 | 6.3201 | 4.1752 | 48.1678 | 1.8022 | 1.2391 | 97.9385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.1896 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 51.0623 | 6.6 | 1.49700 / 81.61 | element 2 |
| 3 | -2199.3530 | 0.2 | air |  |
| 4 | 50.7015 | 4.4 | 1.51742 / 52.15 | element 3 |
| 5 | 191.3145 | d5 | air |  |
| 6 | 112.9542 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 11.5356 | 6.45 | air |  |
| 8 | -25.5345 | 1 | 1.53500 / 55.73 | element 5, asphere |
| 9 | 253.4659 | 0.2 | air | asphere |
| 10 | 53.6438 | 4.2 | 1.80518 / 25.46 | element 6 |
| 11 | -22.7346 | 0.45 | air |  |
| 12 | -19.1805 | 0.7 | 1.77250 / 49.62 | element 7 |
| 13 | -303.7382 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 32.6128 | 3.5 | 1.48749 / 70.44 | element 8 |
| 16 | -32.7476 | 1.9584 | air |  |
| 17 | 23.4210 | 3.2 | 1.48749 / 70.44 | element 9 |
| 18 | -110.3197 | 0.7124 | air |  |
| 19 | -39.7524 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | -279.6236 | 1.981 | air |  |
| 21 | -48.9769 | 0.2 | 1.51460 / 49.96 | element 11, asphere |
| 22 | -47.3943 | 0.7 | 1.83400 / 37.34 | element 12 |
| 23 | 17.7265 | 3 | 1.80518 / 25.46 | element 13 |
| 24 | 275.6367 | d24 | air |  |
| 25 | 73.6976 | 1.2 | 1.53500 / 55.73 | element 14, asphere |
| 26 | 89.7986 | 0.4 | air | asphere |
| 27 | 42.8259 | 5.4 | 1.51680 / 64.20 | element 15 |
| 28 | -19.5559 | 0.2 | air |  |
| 29 | -36.5360 | 0.8 | 1.90366 / 31.31 | element 16 |
| 30 | 30.8600 | 0.3 | air |  |
| 31 | 36.2216 | 4.5 | 1.61293 / 37.00 | element 17 |
| 32 | -33.8270 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.33473E-05 | 1.7723E-07 | -5.18213E-09 | 6.79789E-12 |
| 9 | 0 | -5.52099E-05 | 7.51859E-08 | -5.23026E-09 | 1.30884E-11 |
| 21 | 0 | 1.10042E-05 | -1.57968E-08 | 3.75737E-10 | -2.06912E-12 |
| 25 | 0 | 2.65603E-05 | -4.45369E-07 | -4.33119E-09 | 2.06376E-11 |
| 26 | 0 | 6.90461E-05 | -3.96186E-07 | -4.53212E-09 | 2.55274E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5398 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.6507 | mm | 0.00927 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 60.1148 | mm | 0.24 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 77.3929 | mm | 0.0301 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 194.932 | mm | 0.78 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.9385 | mm | 0.0975 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
