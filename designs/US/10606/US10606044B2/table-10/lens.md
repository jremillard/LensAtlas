# Zoom lens, 19 elements, 28.8734 to 101.8139 mm, f/4.0979 to 4.1371

- lens: US10606044B2/table-10
- source: US10606044B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8734 to 101.8139
- f_number: 4.0979 to 4.1371
- half_field_deg: 37.5234 to 11.7634
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 19
elements and 3 aspheric surfaces. The focal length is 28.8734 to 101.8139 mm at f/4.0979 to 4.1371,
with a half field of 37.5234 to 11.7634 degrees. The table gives 3 positions.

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
| 1 | 28.8734 | 4.0979 | 37.5234 | 3.8463 | 18.2661 | 7.2468 | 36.8313 |
| 2 | 51.3899 | 4.0767 | 22.5913 | 16.964 | 7.743 | 2.3605 | 52.5564 |
| 3 | 101.8139 | 4.1371 | 11.7634 | 40.6476 | 0.5043 | 0.5 | 69.8694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5786 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 52.0510 | 5.7399 | 1.49700 / 81.61 | element 2 |
| 3 | 106.4012 | 0.2 | air |  |
| 4 | 63.0821 | 4.9356 | 1.59282 / 68.62 | element 3 |
| 5 | 153.2269 | d5 | air |  |
| 6 | 155.9684 | 0.3 | 1.51460 / 49.96 | element 4, asphere |
| 7 | 83.7613 | 1 | 1.72916 / 54.67 | element 5 |
| 8 | 17.1990 | 6.6068 | air |  |
| 9 | -61.2404 | 0.8 | 1.56883 / 56.36 | element 6 |
| 10 | 17.1285 | 9.0362 | 1.64769 / 33.84 | element 7 |
| 11 | -49.9502 | 2.2606 | air |  |
| 12 | -19.4312 | 0.8 | 1.72916 / 54.67 | element 8 |
| 13 | -36.8713 | 0.2 | 1.51460 / 49.96 | element 9 |
| 14 | -36.8713 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 65.5383 | 0.5 | 1.94595 / 17.98 | element 10 |
| 17 | 39.3437 | 7.4492 | 1.59349 / 67.00 | element 11 |
| 18 | -18.5719 | 0.8 | 1.80420 / 46.50 | element 12 |
| 19 | -74.4273 | 0.2 | air |  |
| 20 | 126.2989 | 1.8161 | 1.94595 / 17.98 | element 13 |
| 21 | -303.2145 | d21 | air |  |
| 22 | 32.3007 | 9.3998 | 1.59282 / 68.62 | element 14 |
| 23 | -30.0473 | 0.8 | 2.00100 / 29.13 | element 15 |
| 24 | -46.6951 | 0.6219 | air |  |
| 25 | 30.0832 | 1.5814 | 1.77250 / 49.62 | element 16 |
| 26 | 14.2447 | 6.1504 | 1.49700 / 81.61 | element 17 |
| 27 | 27.1131 | 4.2811 | air |  |
| 28 | -75.1949 | 0.2 | 1.51460 / 49.96 | element 18, asphere |
| 29 | -59.0799 | 1 | 1.48749 / 70.44 | element 19 |
| 30 | -108.1864 | d30 | air |  |
| 31 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.145E-05 | -1.48891E-08 | 1.33519E-10 | -5.07198E-13 | 9.51179E-16 |
| 14 | 0 | -6.02882E-06 | -2.28893E-08 | 1.67325E-10 | -6.47292E-13 | 0 |
| 28 | 0 | -2.18758E-05 | -5.11023E-08 | 1.62336E-10 | -1.56674E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8734 | mm | 0.115 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.122 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 51.3899 | mm | 0.206 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0889 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 101.8139 | mm | 0.407 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0509 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
