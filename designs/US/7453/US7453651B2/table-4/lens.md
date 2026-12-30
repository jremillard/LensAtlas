# Zoom lens, 7 elements, 6.45 to 18.4 mm, f/2.88 to 5.23

- lens: US7453651B2/table-4
- source: US7453651B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.4
- f_number: 2.88 to 5.23
- half_field_deg: 36.575 to 13.715
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 4 aspheric surfaces. The focal length is 6.45 to 18.4 mm at f/2.88 to 5.23, with
a half field of 36.575 to 13.715 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 2.88 | 36.575 | 17.1 | 4.98 | 0.63 | 0.49717 |
| 2 | 10.9 | 3.74 | 22.585 | 7.64 | 4.53 | 4.19 | 0.50853 |
| 3 | 18.4 | 5.23 | 13.715 | 2.14 | 3.66 | 10.62 | 0.5352 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.507 | 0.72 | 1.82080 / 42.71 | element 1, asphere |
| 2 | 6.505 | 2.87 | air | asphere |
| 3 | 9.515 | 1.52 | 1.92110 / 22.4 | element 2 |
| 4 | 15.050 | d4 | air |  |
| 5 | 8.796 | 1.27 | 1.51823 / 58.96 | element 3 |
| 6 | -32.115 | 0.2 | air |  |
| 7 | 4.342 | 1.38 | 1.49700 / 81.61 | element 4, asphere |
| 8 | 8.547 | 0.58 | air | asphere |
| 9 | 6.356 | 0.4 | 2.00170 / 20.6 | element 5 |
| 10 | 3.816 | 3.07 | air |  |
| 11 | -2288.032 | 1.05 | 1.59270 / 35.45 | element 6 |
| 12 | -11.653 | d12 | air |  |
| 13 | -8.220 | 0.81 | 1.52470 / 56.24 | element 7 |
| 14 | -17.776 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 | prism, filter or cover glass |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.51680 / 64.2 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.53079E-04 | -5.18867E-05 | 1.99029E-06 | -4.00566E-08 | 3.59164E-10 | -2.76419E-13 | -1.00919E-14 |
| 2 | 0 | 6.77286E-04 | -4.69717E-05 | 1.81168E-07 | 7.71077E-08 | -2.60347E-09 | 9.1877E-12 | 3.63639E-13 |
| 7 | 0 | -3.38376E-04 | 3.79659E-05 | -7.70822E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 4.70401E-04 | 5.46777E-05 | -1.02995E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.0436 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.4 | mm | 0.0736 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
- The text gives the place of the stop: right in front of the third lens element.
- The table prints 9.07 for the Abbe number of element 3. This is a misprint of 58.96: the other
  examples print 58.96 with the same index 1.51823.
