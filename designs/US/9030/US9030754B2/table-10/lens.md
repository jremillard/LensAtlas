# Zoom lens, 17 elements, 18.5399 to 194.9318 mm, f/3.4035 to 6.7162

- lens: US9030754B2/table-10
- source: US9030754B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5399 to 194.9318
- f_number: 3.4035 to 6.7162
- half_field_deg: 39.6098 to 4.1803
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.5399 to 194.9318 mm at f/3.4035 to 6.7162, with a half field of
39.6098 to 4.1803 degrees. The table gives 3 positions.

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
| 1 | 18.5399 | 3.4035 | 39.6098 | 1.582 | 25.1338 | 9.8417 | 43.2506 |
| 2 | 60.182 | 5.141 | 13.219 | 24.7478 | 10.4459 | 2.8601 | 76.7171 |
| 3 | 194.9318 | 6.7162 | 4.1803 | 47.5001 | 1.8808 | 1.2014 | 101.2265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.6769 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 54.5491 | 6.6 | 1.49700 / 81.61 | element 2 |
| 3 | -744.1960 | 0.2 | air |  |
| 4 | 51.0812 | 4.4 | 1.51742 / 52.15 | element 3 |
| 5 | 211.4159 | d5 | air |  |
| 6 | 116.4863 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 12.9553 | 6.45 | air |  |
| 8 | -30.6216 | 1 | 1.53500 / 55.73 | element 5, asphere |
| 9 | 43.1756 | 0.2 | air | asphere |
| 10 | 36.8962 | 4.2 | 1.80518 / 25.46 | element 6 |
| 11 | -24.1585 | 0.45 | air |  |
| 12 | -18.9815 | 0.7 | 1.77250 / 49.62 | element 7 |
| 13 | -2518.8300 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 44.4322 | 3.5 | 1.48749 / 70.44 | element 8 |
| 16 | -27.9130 | 2.0548 | air |  |
| 17 | 24.4675 | 3.2 | 1.48749 / 70.44 | element 9 |
| 18 | -72.5666 | 0.6314 | air |  |
| 19 | -39.6143 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | -254.6992 | 1.896 | air |  |
| 21 | -42.9576 | 0.2 | 1.51460 / 49.96 | element 11, asphere |
| 22 | -44.5492 | 0.7 | 1.83400 / 37.34 | element 12 |
| 23 | 16.8661 | 3 | 1.80518 / 25.46 | element 13 |
| 24 | 152.9125 | d24 | air |  |
| 25 | 27.6365 | 2 | 1.53500 / 55.73 | element 14, asphere |
| 26 | 36.8612 | 0.4 | air | asphere |
| 27 | 33.0498 | 5.4 | 1.51680 / 64.20 | element 15 |
| 28 | -23.9442 | 0.2 | air |  |
| 29 | -123.2342 | 0.8 | 1.90366 / 31.31 | element 16 |
| 30 | 21.0304 | 0.5096 | air |  |
| 31 | 24.4600 | 4.5 | 1.61293 / 37.00 | element 17 |
| 32 | -69.0950 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.75012E-05 | 4.52637E-07 | -8.42515E-09 | 7.80026E-11 |
| 9 | 0 | -6.10468E-05 | 4.76965E-07 | -8.79289E-09 | 7.94088E-11 |
| 21 | 0 | 1.29035E-05 | -9.0954E-09 | 1.16929E-10 | -4.20437E-13 |
| 25 | 0 | 4.74367E-06 | -4.86981E-07 | -2.7049E-09 | 2.45037E-12 |
| 26 | 0 | 4.3469E-05 | -5.05282E-07 | -3.68874E-09 | 1.6224E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5399 | mm | 0.0742 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.2506 | mm | 0.00927 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 60.182 | mm | 0.241 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.7171 | mm | 0.0301 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 194.9318 | mm | 0.78 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 101.2265 | mm | 0.0975 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
