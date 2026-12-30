# Zoom lens, 13 elements, 14.73 to 69.71 mm, f/2.88 to 4.94

- lens: US7649693B2/table-1
- source: US7649693B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.73 to 69.71
- f_number: 2.88 to 4.94
- half_field_deg: 42.31 to 10.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pick-up apparatus". It has 13
elements and 4 aspheric surfaces. The focal length is 14.73 to 69.71 mm at f/2.88 to 4.94, with a
half field of 42.31 to 10.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d14 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.73 | 2.88 | 42.31 | 1 | 41.12 | 4.243 | 4.647 | 4.556 | 2.5 |
| 2 | 32.05 | 3.78 | 21.6 | 21.962 | 14.134 | 4.949 | 3.942 | 8.026 | 10.508 |
| 3 | 69.71 | 4.94 | 10.35 | 52.715 | 1 | 7.39 | 1.5 | 13.707 | 21.754 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.293 | 5.384 | 1.4875 / 70.441 | element 1 |
| 2 | 22777.974 | d2 | air |  |
| 3 | 606.965 | 0.2 | 1.5361 / 41.2 | element 2, asphere |
| 4 | 147.526 | 1.5 | 1.8350 / 42.984 | element 3 |
| 5 | 19.773 | 7.766 | air |  |
| 6 | 47107.787 | 1.1 | 1.8350 / 42.984 | element 4 |
| 7 | 34.902 | 3.657 | air |  |
| 8 | 49.228 | 3.258 | 1.9229 / 20.884 | element 5 |
| 9 | 805.396 | d9 | air |  |
| 10 | 16.118 | 4.157 | 1.5831 / 59.46 | element 6, asphere |
| 11 | -62.255 | 3.443 | air | asphere |
| 12 | infinity | 3 | air | stop |
| 13 | 28.928 | 0.9 | 1.9229 / 20.884 | element 7 |
| 14 | 14.588 | d14 | air |  |
| 15 | 25.650 | 4.511 | 1.4970 / 81.608 | element 8 |
| 16 | -10.988 | 0.9 | 1.7292 / 54.674 | element 9 |
| 17 | -19.579 | d17 | air |  |
| 18 | -199.771 | 1.6 | 1.5831 / 59.46 | element 10, asphere |
| 19 | 184.409 | d19 | air |  |
| 20 | -12.900 | 1 | 1.8340 / 37.345 | element 11 |
| 21 | 89.461 | 0.703 | air |  |
| 22 | 1121.947 | 3.379 | 1.5814 / 40.888 | element 12 |
| 23 | -23.344 | 0.2 | air |  |
| 24 | 50.317 | 2.956 | 1.9229 / 20.884 | element 13 |
| 25 | -147.936 | d25 | air |  |
| 26 | infinity | 1.2 | 1.5168 / 64.198 | prism, filter or cover glass |
| 27 | infinity | 1.62 | 1.5523 / 63.424 | prism, filter or cover glass |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.455E-06 | -1.52E-08 | 1.95E-11 | -1.38E-14 |
| 10 | 0 | -2.379E-05 | -2.911E-08 | -1.48E-11 | -3.23E-13 |
| 11 | 0 | 1.668E-05 | -1.816E-09 | 3.62E-11 | 0 |
| 18 | 0 | 2.362E-05 | 7.53E-08 | 8.09E-10 | -4.7E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.73 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0391 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.05 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 69.71 | mm | 0.279 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0349 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, none, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30.
