# Zoom lens, 19 elements, 28.8722 to 101.8262 mm, f/4.1094 to 4.1517

- lens: US10606044B2/table-7
- source: US10606044B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8722 to 101.8262
- f_number: 4.1094 to 4.1517
- half_field_deg: 37.667 to 11.7613
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 19
elements and 3 aspheric surfaces. The focal length is 28.8722 to 101.8262 mm at f/4.1094 to 4.1517,
with a half field of 37.667 to 11.7613 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8722 | 4.1094 | 37.667 | 3.7447 | 17.7933 | 6.8854 | 37.9586 |
| 2 | 51.3877 | 4.0957 | 22.5987 | 17.1253 | 7.6993 | 2.3225 | 53.3945 |
| 3 | 101.8262 | 4.1517 | 11.7613 | 39.5947 | 0.5028 | 0.5 | 70.5912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.8944 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 53.2990 | 5.6825 | 1.49700 / 81.61 | element 2 |
| 3 | 110.1485 | 0.2 | air |  |
| 4 | 60.6681 | 5.3003 | 1.59282 / 68.62 | element 3 |
| 5 | 161.1727 | d5 | air |  |
| 6 | 141.3391 | 0.3 | 1.51460 / 49.96 | element 4, asphere |
| 7 | 92.6708 | 1 | 1.72916 / 54.67 | element 5 |
| 8 | 16.7772 | 6.4186 | air |  |
| 9 | -54.3686 | 0.8 | 1.56883 / 56.36 | element 6 |
| 10 | 16.8054 | 9.0993 | 1.64769 / 33.84 | element 7 |
| 11 | -47.8220 | 2.0378 | air |  |
| 12 | -19.1205 | 0.8 | 1.72916 / 54.67 | element 8 |
| 13 | -35.5757 | 0.2 | 1.51460 / 49.96 | element 9 |
| 14 | -35.5757 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 52.8451 | 0.5 | 1.92286 / 20.88 | element 10 |
| 17 | 36.9595 | 7.3993 | 1.49700 / 81.61 | element 11 |
| 18 | -19.0480 | 0.8 | 1.80420 / 46.5 | element 12 |
| 19 | -56.1874 | 0.2 | air |  |
| 20 | 218.0432 | 1.8427 | 1.92286 / 20.88 | element 13 |
| 21 | -144.3735 | d21 | air |  |
| 22 | 35.4970 | 9.3247 | 1.59282 / 68.62 | element 14 |
| 23 | -28.6508 | 0.8 | 2.00100 / 29.13 | element 15 |
| 24 | -43.0595 | 0.2712 | air |  |
| 25 | 30.6853 | 2.6206 | 1.77250 / 49.62 | element 16 |
| 26 | 14.7798 | 5.9929 | 1.49700 / 81.61 | element 17 |
| 27 | 27.6085 | 4.2215 | air |  |
| 28 | -83.8550 | 0.2 | 1.51460 / 49.96 | element 18, asphere |
| 29 | -63.8146 | 1 | 1.48749 / 70.44 | element 19 |
| 30 | -117.1399 | d30 | air |  |
| 31 | infinity | 2 | 1.51680 / 64.2 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.18407E-05 | -1.63549E-08 | 1.63556E-10 | -6.83717E-13 | 1.38615E-15 |
| 14 | 0 | -6.38264E-06 | -1.92562E-08 | 1.14299E-10 | -3.95171E-13 | 0 |
| 28 | 0 | -2.15995E-05 | -4.6768E-08 | 1.32958E-10 | -1.32141E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8722 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 51.3877 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0657 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 101.8262 | mm | 0.407 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0509 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
