# Zoom lens, 17 elements, 18.54 to 194.9318 mm, f/3.6232 to 6.3201

- lens: US9030754B2/table-16
- source: US9030754B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 194.9318
- f_number: 3.6232 to 6.3201
- half_field_deg: 39.6086 to 4.1751
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.54 to 194.9318 mm at f/3.6232 to 6.3201, with a half field of
39.6086 to 4.1751 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.6232 | 39.6086 | 1.5679 | 27.3496 | 9.1029 | 42.79822 |
| 2 | 60.1123 | 5.2074 | 13.2574 | 24.5305 | 11.1325 | 3.0915 | 76.7832 |
| 3 | 194.9318 | 6.3201 | 4.1751 | 47.0537 | 1.9807 | 1.2021 | 99.70366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.7711 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 58.2256 | 6.6 | 1.49700 / 81.61 | element 2 |
| 3 | -464.8530 | 0.2 | air |  |
| 4 | 48.7486 | 4.4 | 1.51742 / 52.15 | element 3 |
| 5 | 191.5000 | d5 | air |  |
| 6 | 191.5000 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 13.5213 | 6.45 | air |  |
| 8 | -26.2868 | 1 | 1.53500 / 55.73 | element 5, asphere |
| 9 | 66.1801 | 0.2 | air | asphere |
| 10 | 54.6432 | 4.2 | 1.80518 / 25.46 | element 6 |
| 11 | -22.6225 | 0.45 | air |  |
| 12 | -19.2728 | 0.7 | 1.77250 / 49.62 | element 7 |
| 13 | -238.9571 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 31.9118 | 3.5 | 1.48749 / 70.44 | element 8 |
| 16 | -34.5240 | 2.4976 | air |  |
| 17 | 22.7369 | 3.2 | 1.48749 / 70.44 | element 9 |
| 18 | -114.8993 | 0.5 | air |  |
| 19 | -48.0417 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | 1354.5969 | 1.5068 | air |  |
| 21 | -42.8017 | 0.2 | 1.51460 / 49.96 | element 11, asphere |
| 22 | -41.7755 | 0.7 | 1.83400 / 37.34 | element 12 |
| 23 | 18.1218 | 3 | 1.80518 / 25.46 | element 13 |
| 24 | 511.6480 | d24 | air |  |
| 25 | 34.9797 | 1.2 | 1.53500 / 55.73 | element 14, asphere |
| 26 | 60.6849 | 0.4 | air | asphere |
| 27 | 45.8144 | 5.4 | 1.51680 / 64.20 | element 15 |
| 28 | -22.7514 | 0.2 | air |  |
| 29 | -50.7204 | 0.8 | 1.90366 / 31.31 | element 16 |
| 30 | 25.4079 | 0.3 | air |  |
| 31 | 29.9097 | 4.5 | 1.61293 / 37.00 | element 17 |
| 32 | -42.6319 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.57783E-05 | 3.47553E-07 | -4.49279E-09 | 3.46545E-11 |
| 9 | 0 | -4.37479E-05 | 2.09462E-07 | -2.47794E-09 | 2.17697E-11 |
| 21 | 0 | 1.12892E-05 | -2.03616E-08 | 1.3939E-10 | -7.50392E-13 |
| 25 | 0 | 1.0631E-05 | -5.00666E-07 | -3.57362E-09 | 2.31277E-11 |
| 26 | 0 | 4.90997E-05 | -4.91326E-07 | -4.07391E-09 | 2.72747E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 60.1123 | mm | 0.24 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 194.9318 | mm | 0.78 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
