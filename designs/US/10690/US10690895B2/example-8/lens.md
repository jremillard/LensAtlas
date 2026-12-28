# Zoom lens, 17 elements, 12.239 to 98.018 mm, f/2.88 to 4.04

- lens: US10690895B2/example-8
- source: US10690895B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.239 to 98.018
- f_number: 2.88 to 4.04
- half_field_deg: 42.85 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 9 aspheric surfaces. The focal length is 12.239 to 98.018 mm at f/2.88
to 4.04, with a half field of 42.85 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 12.239 | 2.878 | 42.85 | 0.6 | 36.886 | 2.5 | 7.702 |
| 2 | 34.633 | 3.86 | 17 | 19.6 | 12.427 | 12.333 | 16.817 |
| 3 | 98.018 | 4.043 | 6.1 | 49.206 | 1 | 25.231 | 16.902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.362 | 2.2 | 1.85478 / 24.8 | element 1 |
| 2 | 65.713 | 5.265 | 1.497 / 81.61 | element 2 |
| 3 | 804.941 | 0.15 | air |  |
| 4 | 56.711 | 4.04 | 1.497 / 81.61 | element 3 |
| 5 | 150.833 | d5 | air |  |
| 6 | 200 | 1.8 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 12.446 | 9.25 | air | asphere |
| 8 | -21.103 | 1.2 | 1.497 / 81.61 | element 5 |
| 9 | -346.622 | 3.486 | 1.85478 / 24.8 | element 6 |
| 10 | -22.905 | 1.035 | air |  |
| 11 | -17.268 | 1.2 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -42.882 | d12 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 21.818 | 4.671 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -222.346 | 1.854 | air | asphere |
| 16 | 32.622 | 4.522 | 1.48749 / 70.23 | element 9 |
| 17 | -60.155 | 0.3 | air |  |
| 18 | 70.858 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 13.249 | 4.365 | 1.51823 / 58.9 | element 11 |
| 20 | 32.193 | 1 | air |  |
| 21 | 22.863 | 1 | 1.74077 / 27.79 | element 12 |
| 22 | 17.843 | 0.2 | air |  |
| 23 | 17.993 | 5.711 | 1.497 / 81.61 | element 13, asphere |
| 24 | -41.482 | d24 | air | asphere |
| 25 | 766.427 | 1 | 1.883 / 40.8 | element 14 |
| 26 | 13.824 | 2.028 | 1.89286 / 20.36 | element 15 |
| 27 | 21.179 | d27 | air |  |
| 28 | 34.859 | 1.4 | 1.92286 / 18.9 | element 16 |
| 29 | 30.846 | 6.759 | 1.497 / 81.61 | element 17 |
| 30 | -31.743 | 15.319 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.7203E-06 | 1.7291E-08 | -4.1594E-12 | 0 |
| 7 | 0 | -2.4489E-05 | -9.9069E-08 | -3.5578E-10 | -1.9169E-12 |
| 11 | 0 | 6.7356E-06 | -1.6986E-08 | -1.4198E-11 | 0 |
| 12 | 0 | -7.1761E-06 | -4.9345E-08 | 0 | 0 |
| 14 | 0 | -7.8682E-06 | -1.6447E-08 | 8.3392E-11 | -6.661E-13 |
| 15 | 0 | 1.6823E-05 | -4.5088E-09 | 5.1032E-11 | -5.4726E-13 |
| 23 | 0 | -5.6E-06 | -9.0015E-10 | 0 | 0 |
| 24 | 0 | 1.0524E-05 | 1.6467E-10 | -2.3347E-11 | 0 |
| 30 | 0 | 1.08E-05 | -2.468E-08 | 4.9501E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.239 | mm | 0.049 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.319 | mm | 0.0613 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 34.633 | mm | 0.139 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.319 | mm | 0.0613 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 98.018 | mm | 0.392 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.319 | mm | 0.0613 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
