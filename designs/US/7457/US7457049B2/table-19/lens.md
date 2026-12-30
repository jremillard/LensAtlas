# Zoom lens, 18 elements, 18.594 to 193.984 mm, f/3.61 to 5.77

- lens: US7457049B2/table-19
- source: US7457049B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.594 to 193.984
- f_number: 3.61 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 18
elements and 3 aspheric surfaces. The focal length is 18.594 to 193.984 mm at f/3.61 to 5.77. The
table gives 3 positions.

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
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d21 | d31 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 18.594 | 3.61 | 2.398 | 24.235 | 7.722 | 34.411 | 2.09212 |
| 2 | 60.057 | 5.4 | 30.162 | 10.248 | 2.826 | 60.575 | 2.07128 |
| 3 | 193.984 | 5.77 | 54.412 | 1 | 1.6 | 75.309 | 2.06178 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.743 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 65.150 | 7.34 | 1.49700 / 81.6 | element 2 |
| 3 | -1083.310 | 0.1 | air |  |
| 4 | 58.682 | 5.44 | 1.72916 / 54.7 | element 3 |
| 5 | 171.718 | d5 | air |  |
| 6 | 269.978 | 0.02 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 95.628 | 1 | 1.83500 / 43.0 | element 5 |
| 8 | 14.081 | 6.21 | air |  |
| 9 | -29.358 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 41.488 | 0.1 | air |  |
| 11 | 31.601 | 5.07 | 1.84666 / 23.8 | element 7 |
| 12 | -31.601 | 2.86 | air |  |
| 13 | -18.208 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -41.239 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 46.135 | 0.16 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 56.324 | 3.37 | 1.43875 / 94.9 | element 10 |
| 18 | -42.910 | 0.1 | air |  |
| 19 | 21.523 | 5.32 | 1.51742 / 52.2 | element 11 |
| 20 | -27.127 | 1 | 1.83400 / 37.3 | element 12 |
| 21 | 48.546 | d21 | air |  |
| 22 | 26.135 | 0.02 | 1.53610 / 41.2 | element 13, asphere |
| 23 | 27.872 | 4.34 | 1.56883 / 56.0 | element 14 |
| 24 | -47.251 | 0.1 | air |  |
| 25 | 67.651 | 2.93 | 1.61310 / 44.4 | element 15 |
| 26 | -85.508 | 0.56 | air |  |
| 27 | -884.005 | 1 | 1.83400 / 37.3 | element 16 |
| 28 | 18.397 | 1.78 | air |  |
| 29 | 82.030 | 4.94 | 1.60562 / 43.9 | element 17 |
| 30 | -17.056 | 1 | 1.83400 / 37.3 | element 18 |
| 31 | -39.619 | d31 | air |  |
| 32 | 4.00 | 1.5168 | air |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 2.37306E-05 | -6.70281E-08 | 2.53625E-10 | -3.77265E-13 |
| 16 | -1 | 2.94368E-06 | -1.10467E-07 | 1.96479E-09 | -1.07803E-11 |
| 22 | -1 | -1.67855E-05 | 6.46721E-08 | -7.49482E-10 | 2.94548E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.594 | mm | 0.0744 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 60.057 | mm | 0.24 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 193.984 | mm | 0.776 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
