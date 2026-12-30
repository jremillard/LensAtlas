# Zoom lens, 17 elements, 10.31 to 100.6 mm, f/3.657 to 5.799

- lens: US9148576B2/table-13
- source: US9148576B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.31 to 100.6
- f_number: 3.657 to 5.799
- half_field_deg: 40.1947 to 4.5726
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 17
elements and 4 aspheric surfaces. The focal length is 10.31 to 100.6 mm at f/3.657 to 5.799, with a
half field of 40.1947 to 4.5726 degrees. The table gives 3 positions.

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
| 1 | 10.31 | 3.657 | 40.1947 | 0.931 | 19.0512 | 1.9788 | 7.0763 | 0 |
| 2 | 41.5 | 5.267 | 10.9138 | 19.959 | 4.6009 | 3.7822 | 5.2729 | 13.7884 |
| 3 | 100.6 | 5.799 | 4.5726 | 33.2042 | 1.623 | 0.512 | 8.5431 | 20.145 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.9819 | 1.3 | 1.90366 / 31.31 | element 1 |
| 2 | 36.3975 | 0.01 | 1.56732 / 42.84 | element 2 |
| 3 | 36.3975 | 6.66 | 1.49700 / 81.61 | element 3 |
| 4 | -1186.1757 | 0.2 | air |  |
| 5 | 34.2934 | 4.2232 | 1.61800 / 63.39 | element 4 |
| 6 | 162.5347 | d6 | air |  |
| 7 | 33.6698 | 0.2 | 1.51460 / 49.96 | element 5, asphere |
| 8 | 36.8067 | 0.8 | 1.91082 / 35.25 | element 6 |
| 9 | 8.1262 | 4.0531 | air |  |
| 10 | -29.8667 | 0.65 | 1.91082 / 35.25 | element 7 |
| 11 | 20.0064 | 0.4 | air |  |
| 12 | 15.8824 | 2.9802 | 1.92286 / 20.88 | element 8 |
| 13 | -31.7119 | 0.7663 | air |  |
| 14 | -16.6818 | 0.6 | 1.77250 / 49.62 | element 9 |
| 15 | -54.0405 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 9.0025 | 3.233 | 1.58313 / 59.46 | element 10, asphere |
| 18 | -17.0238 | 0.46 | air | asphere |
| 19 | -52.2330 | 0.5 | 1.90366 / 31.31 | element 11 |
| 20 | 12.6447 | 1.5345 | air |  |
| 21 | 46.2818 | 2.9182 | 1.59282 / 68.62 | element 12 |
| 22 | -9.5695 | d22 | air |  |
| 23 | 100.3805 | 1.2 | 1.80518 / 25.46 | element 13 |
| 24 | -28.6956 | 0.01 | 1.56732 / 42.84 | element 14 |
| 25 | -28.6956 | 0.6 | 1.80139 / 45.45 | element 15 |
| 26 | 19.7020 | d26 | air | asphere |
| 27 | -10.7494 | 0.63 | 1.80518 / 25.46 | element 16 |
| 28 | -17.3803 | 0.2 | air |  |
| 29 | -4854.1028 | 2.1691 | 1.48749 / 70.44 | element 17 |
| 30 | -20.5041 | d30 | air |  |
| 31 | infinity | 9.8 | air |  |
| 32 | infinity | 2.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.8115E-06 | -3.53409E-07 | 2.30973E-09 | -1.22024E-11 |
| 17 | 0 | -1.2866E-04 | 1.17974E-06 | -4.72888E-08 | -2.76128E-09 |
| 18 | 0 | 4.39407E-04 | 1.3355E-06 | -1.82741E-07 | 0 |
| 26 | 0 | -2.01216E-05 | -1.1369E-06 | 1.04261E-07 | -2.22909E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31 | mm | 0.0412 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0329 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 41.5 | mm | 0.166 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0208 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 100.6 | mm | 0.402 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0503 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
