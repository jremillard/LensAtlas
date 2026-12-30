# Zoom lens, 17 elements, 18.609 to 193.925 mm, f/3.61 to 5.77

- lens: US7457049B2/table-1
- source: US7457049B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.609 to 193.925
- f_number: 3.61 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 17
elements and 3 aspheric surfaces. The focal length is 18.609 to 193.925 mm at f/3.61 to 5.77. The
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

| position | focal length | F-number | d5 | d14 | d22 | d30 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.609 | 3.61 | 2.76 | 30.74 | 6.475 | 34.404 | 2.12398 |
| 2 | 60.04 | 5.21 | 30.833 | 12.199 | 2.695 | 60.818 | 2.12377 |
| 3 | 193.925 | 5.77 | 59.564 | 1.001 | 1.741 | 75.6 | 2.13674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.139 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 69.935 | 6.75 | 1.49700 / 81.6 | element 2 |
| 3 | -6256.068 | 0.1 | air |  |
| 4 | 65.908 | 5.18 | 1.72916 / 54.7 | element 3 |
| 5 | 212.268 | d5 | air |  |
| 6 | 923.887 | 0.03 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 125.002 | 1 | 1.83500 / 43.0 | element 5 |
| 8 | 15.334 | 6.39 | air |  |
| 9 | -32.817 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 51.486 | 0.1 | air |  |
| 11 | 36.593 | 4.7 | 1.84666 / 23.8 | element 7 |
| 12 | -36.593 | 2.24 | air |  |
| 13 | -18.995 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -32.495 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 34.600 | 0.15 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 36.544 | 3.16 | 1.49700 / 81.6 | element 10 |
| 18 | -655.923 | 0.1 | air |  |
| 19 | 21.362 | 5.02 | 1.48749 / 70.4 | element 11 |
| 20 | -44.594 | 0.67 | air |  |
| 21 | -27.873 | 1 | 1.83400 / 37.3 | element 12 |
| 22 | 258.467 | d22 | air |  |
| 23 | 56.957 | 0.14 | 1.53610 / 41.2 | element 13, asphere |
| 24 | 150.404 | 3.54 | 1.54072 / 47.2 | element 14 |
| 25 | -31.968 | 0.1 | air |  |
| 26 | 90.189 | 3.46 | 1.51742 / 52.2 | element 15 |
| 27 | -40.231 | 0.1 | air |  |
| 28 | 71.520 | 1 | 1.83400 / 37.3 | element 16 |
| 29 | 15.133 | 3.15 | 1.51680 / 64.2 | element 17 |
| 30 | 23.842 | d30 | air |  |
| 31 | 4.00 | 1.5168 | air |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 2.28361E-05 | -4.47122E-08 | 9.9225E-11 | 7.1614E-14 |
| 16 | -1 | 1.10863E-05 | -7.06322E-09 | 5.21498E-10 | 0 |
| 23 | -1 | -4.96143E-05 | 3.47894E-08 | -3.06711E-11 | -1.15546E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.609 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 60.04 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 193.925 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
