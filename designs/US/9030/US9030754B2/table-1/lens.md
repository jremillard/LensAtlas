# Zoom lens, 17 elements, 18.5367 to 194.9328 mm, f/3.6102 to 6.3504

- lens: US9030754B2/table-1
- source: US9030754B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5367 to 194.9328
- f_number: 3.6102 to 6.3504
- half_field_deg: 39.3985 to 4.176
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.5367 to 194.9328 mm at f/3.6102 to 6.3504, with a half field of
39.3985 to 4.176 degrees. The table gives 3 positions.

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
| 1 | 18.5367 | 3.6102 | 39.3985 | 1.5834 | 27.0352 | 8.0484 | 43.6191 |
| 2 | 60.0953 | 5.1533 | 13.1639 | 26.0201 | 11.2267 | 3.4417 | 75.7442 |
| 3 | 194.9328 | 6.3504 | 4.176 | 47.9967 | 1.8173 | 1.7318 | 97.0219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.2809 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 52.5933 | 6.6 | 1.49700 / 81.61 | element 2 |
| 3 | -614.1709 | 0.2 | air |  |
| 4 | 51.3606 | 4.4 | 1.51742 / 52.15 | element 3 |
| 5 | 174.6119 | d5 | air |  |
| 6 | 170.7500 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 12.7102 | 6.45 | air |  |
| 8 | -29.7960 | 1 | 1.53103 / 58.27 | element 5, asphere |
| 9 | 69.1204 | 0.2 | air | asphere |
| 10 | 50.9813 | 4.2 | 1.80518 / 25.46 | element 6 |
| 11 | -23.0148 | 0.45 | air |  |
| 12 | -19.4291 | 0.7 | 1.77250 / 49.62 | element 7 |
| 13 | -433.4039 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 30.2112 | 3.5 | 1.48749 / 70.44 | element 8 |
| 16 | -37.6753 | 2.5202 | air |  |
| 17 | 22.4251 | 3.2 | 1.48749 / 70.44 | element 9 |
| 18 | -111.3518 | 0.47 | air |  |
| 19 | -46.0666 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | -1662.1485 | 1.5101 | air |  |
| 21 | -45.6126 | 0.2 | 1.51460 / 49.96 | element 11, asphere |
| 22 | -45.1441 | 0.7 | 1.83400 / 37.34 | element 12 |
| 23 | 17.4864 | 3 | 1.80518 / 25.46 | element 13 |
| 24 | 238.2673 | d24 | air |  |
| 25 | 38.3664 | 1.2 | 1.53103 / 58.27 | element 14, asphere |
| 26 | 43.8962 | 0.2088 | air | asphere |
| 27 | 35.4894 | 5.4 | 1.51680 / 64.20 | element 15 |
| 28 | -21.7154 | 0.2 | air |  |
| 29 | -45.1186 | 0.8 | 1.90366 / 31.31 | element 16 |
| 30 | 27.7122 | 0.33 | air |  |
| 31 | 32.9835 | 4.5 | 1.61293 / 37.00 | element 17 |
| 32 | -37.7350 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.65721E-05 | 2.62792E-07 | -4.94483E-09 | 1.96956E-11 |
| 9 | 0 | -5.19679E-05 | 1.86714E-07 | -4.16967E-09 | 1.29125E-11 |
| 21 | 0 | 1.25827E-05 | -5.42177E-08 | 1.41785E-09 | -9.76635E-12 |
| 25 | 0 | 7.34439E-06 | -5.33421E-07 | -4.03799E-09 | 2.33281E-11 |
| 26 | 0 | 4.99364E-05 | -5.43708E-07 | -3.84796E-09 | 2.68169E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5367 | mm | 0.0741 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.6191 | mm | 0.00927 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 60.0953 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.7442 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 194.9328 | mm | 0.78 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.0219 | mm | 0.0975 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
