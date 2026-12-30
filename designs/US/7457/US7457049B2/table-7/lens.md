# Zoom lens, 18 elements, 18.598 to 193.907 mm, f/3.6 to 5.77

- lens: US7457049B2/table-7
- source: US7457049B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.598 to 193.907
- f_number: 3.6 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 18
elements and 3 aspheric surfaces. The focal length is 18.598 to 193.907 mm at f/3.6 to 5.77. The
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

| position | focal length | F-number | d5 | d14 | d22 | d32 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 18.598 | 3.6 | 2.387 | 24.214 | 8.147 | 34.413 | 2.10518 |
| 2 | 60.059 | 5.4 | 29.293 | 10.021 | 2.991 | 61.771 | 2.09567 |
| 3 | 193.907 | 5.77 | 53.974 | 1 | 1.6 | 76.124 | 2.08959 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.292 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 66.116 | 7.41 | 1.49700 / 81.6 | element 2 |
| 3 | -737.336 | 0.1 | air |  |
| 4 | 58.421 | 5.47 | 1.72916 / 54.7 | element 3 |
| 5 | 171.519 | d5 | air |  |
| 6 | 191.658 | 0.02 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 92.634 | 1 | 1.83500 / 43 | element 5 |
| 8 | 14.069 | 6.6 | air |  |
| 9 | -31.652 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 40.913 | 0.1 | air |  |
| 11 | 30.882 | 5.08 | 1.84666 / 23.8 | element 7 |
| 12 | -30.882 | 1.64 | air |  |
| 13 | -19.594 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -63.415 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 42.742 | 0.2 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 55.950 | 3.14 | 1.49700 / 81.6 | element 10 |
| 18 | -67.808 | 0.1 | air |  |
| 19 | 23.237 | 4.87 | 1.48749 / 70.4 | element 11 |
| 20 | -36.957 | 0.6 | air |  |
| 21 | -33.264 | 1 | 1.83400 / 37.3 | element 12 |
| 22 | 73.583 | d22 | air |  |
| 23 | 35.984 | 0.2 | 1.53610 / 41.2 | element 13, asphere |
| 24 | 50.645 | 3.88 | 1.58267 / 46.5 | element 14 |
| 25 | -37.235 | 0.1 | air |  |
| 26 | 59.720 | 2.76 | 1.58267 / 46.5 | element 15 |
| 27 | -195.429 | 1.04 | air |  |
| 28 | -194.587 | 1 | 1.83400 / 37.2 | element 16 |
| 29 | 23.289 | 1.5 | air |  |
| 30 | 104.381 | 1 | 1.75520 / 27.5 | element 17 |
| 31 | 31.057 | 4.56 | 1.54814 / 45.8 | element 18 |
| 32 | -38.977 | d32 | air |  |
| 33 | 4.00 | 1.5168 | air |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 1.9457E-05 | -4.86659E-08 | 1.82542E-10 | -2.80721E-13 |
| 16 | -1 | 2.94083E-06 | -1.50163E-07 | 2.52438E-09 | -1.45167E-11 |
| 23 | -1 | -2.42694E-05 | 6.53243E-08 | -5.0505E-10 | 1.50844E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.598 | mm | 0.0744 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 60.059 | mm | 0.24 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 193.907 | mm | 0.776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
