# Zoom lens, 17 elements, 10.3 to 100.21 mm, f/3.6579 to 5.876

- lens: US9148576B2/table-17
- source: US9148576B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 100.21
- f_number: 3.6579 to 5.876
- half_field_deg: 40.25 to 4.601
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 17
elements and 4 aspheric surfaces. The focal length is 10.3 to 100.21 mm at f/3.6579 to 5.876, with a
half field of 40.25 to 4.601 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.6579 | 40.25 | 0.93 | 19.9939 | 1.3754 | 6.4996 | 9.8031 |
| 2 | 38.91 | 5.0177 | 11.571 | 21.0041 | 5.7856 | 2.509 | 5.366 | 20.7424 |
| 3 | 100.21 | 5.876 | 4.601 | 33.8012 | 1.5907 | 0.5 | 7.375 | 28.8244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.0172 | 1.3 | 1.91048 / 31.31 | element 1 |
| 2 | 36.2100 | 0.01 | 1.57046 / 42.84 | element 2 |
| 3 | 36.2100 | 6 | 1.49845 / 81.61 | element 3 |
| 4 | -2179.5150 | 0.2 | air |  |
| 5 | 35.2814 | 4.0027 | 1.62032 / 63.39 | element 4 |
| 6 | 183.6531 | d6 | air |  |
| 7 | 42.2125 | 0.2 | 1.51700 / 49.96 | element 5, asphere |
| 8 | 42.6979 | 0.8 | 1.91695 / 35.25 | element 6 |
| 9 | 8.4806 | 4.0102 | air |  |
| 10 | -40.2053 | 0.65 | 1.91695 / 35.25 | element 7 |
| 11 | 19.8739 | 0.4 | air |  |
| 12 | 15.7705 | 2.9108 | 1.93323 / 20.88 | element 8 |
| 13 | -39.4484 | 0.7583 | air |  |
| 14 | -17.4656 | 0.6 | 1.77621 / 49.62 | element 9 |
| 15 | -52.0671 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 8.5883 | 3.075 | 1.58547 / 59.46 | element 10, asphere |
| 18 | -25.0697 | 0.44 | air | asphere |
| 19 | 171.5901 | 0.5 | 1.91048 / 31.31 | element 11 |
| 20 | 10.4093 | 1.6207 | air |  |
| 21 | 25.6522 | 3.1313 | 1.59489 / 68.62 | element 12 |
| 22 | -9.9776 | d22 | air |  |
| 23 | 46.2354 | 1.2 | 1.81263 / 25.46 | element 13 |
| 24 | -53.2640 | 0.01 | 1.57046 / 42.84 | element 14 |
| 25 | -53.2640 | 0.6 | 1.80558 / 45.45 | element 15 |
| 26 | 13.2084 | d26 | air | asphere |
| 27 | -11.9913 | 0.63 | 1.81263 / 25.46 | element 16 |
| 28 | -21.7212 | 0.2 | air |  |
| 29 | 57.2469 | 2.149 | 1.48914 / 70.44 | element 17 |
| 30 | -29.7248 | d30 | air |  |
| 31 | infinity | 2.8 | 1.51872 / 64.20 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 8.18698E-06 | -2.73054E-07 | 1.74363E-09 | -8.23298E-12 |
| 17 | 0 | -1.01823E-04 | 2.8422E-06 | -6.99155E-08 | -7.96183E-10 |
| 18 | 0 | 4.6059E-04 | 3.1883E-06 | -1.41926E-07 | 0 |
| 26 | 0 | -1.47382E-05 | -1.68264E-06 | 1.30906E-07 | -2.85225E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0404 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 38.91 | mm | 0.156 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0195 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 100.21 | mm | 0.401 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0501 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
