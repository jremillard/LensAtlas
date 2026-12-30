# Zoom lens, 20 elements, 24.7626 to 67.8916 mm, f/2.9207 to 2.9224

- lens: US10606044B2/table-13
- source: US10606044B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7626 to 67.8916
- f_number: 2.9207 to 2.9224
- half_field_deg: 42.3268 to 17.2675
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 20
elements and 3 aspheric surfaces. The focal length is 24.7626 to 67.8916 mm at f/2.9207 to 2.9224,
with a half field of 42.3268 to 17.2675 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7626 | 2.9207 | 42.3268 | 2.7009 | 14.4813 | 8.097 | 35 |
| 2 | 42.2135 | 2.9127 | 26.9311 | 14.7764 | 5.1983 | 2.5443 | 48.7335 |
| 3 | 67.8916 | 2.9224 | 17.2675 | 32.2706 | 0.5017 | 0.5 | 59.0745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.7175 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 84.5917 | 5.0219 | 1.61997 / 63.88 | element 2 |
| 3 | 203.8066 | 0.2 | air |  |
| 4 | 57.9825 | 6.8816 | 1.69680 / 55.46 | element 3 |
| 5 | 167.4220 | d5 | air |  |
| 6 | 121.5119 | 0.3 | 1.51460 / 49.96 | element 4, asphere |
| 7 | 73.8870 | 1 | 1.72916 / 54.67 | element 5 |
| 8 | 16.5921 | 8.2341 | air |  |
| 9 | -49.4155 | 0.9792 | 1.83481 / 42.72 | element 6 |
| 10 | 21.8307 | 6.5169 | 2.00100 / 29.13 | element 7 |
| 11 | -89.8329 | 3.8827 | air |  |
| 12 | -20.4352 | 0.8 | 1.72916 / 54.67 | element 8 |
| 13 | -35.2270 | 0.2 | 1.51460 / 49.96 | element 9 |
| 14 | -35.2270 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 53.0947 | 0.8 | 1.92286 / 20.88 | element 10 |
| 17 | 30.7289 | 10.1458 | 1.49700 / 81.61 | element 11 |
| 18 | -19.1143 | 0.8 | 1.77250 / 49.62 | element 12 |
| 19 | -95.5054 | 0.2 | air |  |
| 20 | 192.2312 | 3.4715 | 1.92286 / 20.88 | element 13 |
| 21 | -82.3958 | d21 | air |  |
| 22 | 36.6584 | 7.4797 | 1.61997 / 63.88 | element 14 |
| 23 | -81.9954 | 1.9809 | air |  |
| 24 | -191.2280 | 4.7303 | 1.49700 / 81.61 | element 15 |
| 25 | -35.9632 | 0.8 | 1.92119 / 23.96 | element 16 |
| 26 | -69.0006 | 0.2 | air |  |
| 27 | 30.1487 | 0.8 | 1.83481 / 42.72 | element 17 |
| 28 | 16.5401 | 6.0585 | 1.49700 / 81.61 | element 18 |
| 29 | 39.5339 | 5.1704 | air |  |
| 30 | -153.1941 | 0.2 | 1.51460 / 49.96 | element 19, asphere |
| 31 | -84.6842 | 1 | 1.48749 / 70.44 | element 20 |
| 32 | -120.4974 | d32 | air |  |
| 33 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.17659E-05 | -1.71813E-08 | 9.92318E-11 | -3.11252E-13 | 5.02644E-16 |
| 14 | 0 | -1.47671E-06 | -1.57141E-08 | 8.36707E-11 | -3.05218E-13 | 0 |
| 30 | 0 | -1.83853E-05 | -2.66019E-08 | 7.48453E-11 | -4.73022E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7626 | mm | 0.0991 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.106 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 42.2135 | mm | 0.169 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.041 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 67.8916 | mm | 0.272 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0339 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
