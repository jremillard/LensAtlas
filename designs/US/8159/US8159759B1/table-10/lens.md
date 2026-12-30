# Zoom lens, 10 elements, 5.36 to 20.38 mm, f/1.87 to 2.46

- lens: US8159759B1/table-10
- source: US8159759B1
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 20.38
- f_number: 1.87 to 2.46
- half_field_deg: 45.31 to 12.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.36 to 20.38 mm
at f/1.87 to 2.46, with a half field of 45.31 to 12.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.36 | 1.87 | 45.31 | 0.65 | 16.22 | 4.59 | 2.5 | 0.01459 |
| 2 | 12.12 | 2.19 | 20.76 | 10.38 | 5.18 | 5.81 | 4.47 | 0.01253 |
| 3 | 20.38 | 2.46 | 12.61 | 16.78 | 1.3 | 8.36 | 4.64 | 0.02428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.320 | 0.9 | 1.946 / 17.98 | element 1 |
| 2 | 23.017 | 4.06 | 1.883 / 40.81 | element 2 |
| 3 | 130.576 | d3 | air |  |
| 4 | 191.465 | 1 | 1.805 / 40.90 | element 3, asphere |
| 5 | 7.035 | 4.43 | air | asphere |
| 6 | -27.034 | 0.55 | 1.713 / 53.94 | element 4 |
| 7 | 88.521 | 0.3 | air |  |
| 8 | 22.066 | 1.66 | 2.099 / 16.80 | element 5, asphere |
| 9 | 82.712 | d9 | air | asphere |
| 10 | infinity | 0.6 | air | stop |
| 11 | 7.614 | 2.28 | 1.740 / 48.50 | element 6, asphere |
| 12 | -28.070 | 0.2 | air | asphere |
| 13 | 8.773 | 1.58 | 1.497 / 81.61 | element 7 |
| 14 | 70.708 | 0.48 | 1.847 / 23.78 | element 8 |
| 15 | 5.481 | 1.29 | air |  |
| 16 | -12.863 | 1.37 | 1.497 / 81.61 | element 9 |
| 17 | -7.563 | d17 | air |  |
| 18 | 11.157 | 1.55 | 1.805 / 40.90 | element 10, asphere |
| 19 | 20.780 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.517 / 64.17 | prism, filter or cover glass |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.5 | 1.517 / 64.17 | prism, filter or cover glass |
| 23 | infinity | 0.6 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 1 | 1.42657E-04 | -2.713131E-06 | 2.042777E-08 | -6.056474E-11 |
| 5 | -0.384287 | 2.285077E-04 | 3.673567E-06 | -6.905222E-08 | 6.441177E-11 |
| 8 | -0.837898 | -2.702945E-05 | 7.213373E-07 | -2.039381E-08 | 0 |
| 9 | -316.605354 | 1.109202E-05 | -6.048329E-07 | -1.06882E-08 | 0 |
| 11 | -0.202241 | -1.91312E-04 | 2.923898E-06 | -6.703731E-08 | 0 |
| 12 | -0.285975 | 2.736822E-04 | 7.561435E-07 | -4.203271E-08 | 0 |
| 18 | -0.400227 | -1.255146E-04 | 2.120101E-06 | -6.323708E-10 | 0 |
| 19 | -0.433684 | -1.52126E-04 | 1.545545E-06 | 1.759923E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.12 | mm | 0.0485 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 20.38 | mm | 0.0815 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
