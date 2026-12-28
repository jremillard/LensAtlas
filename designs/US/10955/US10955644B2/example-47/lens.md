# Zoom lens, 23 elements, 152.03 to 389.51 mm, f/4.55

- lens: US10955644B2/example-47
- source: US10955644B2
- example: Example 47, TABLE-US-00049 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.03 to 389.51
- f_number: 4.55
- half_field_deg: 4.07 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 23 elements and 2 aspheric surfaces. The
focal length is 152.03 to 389.51 mm at f/4.55, with a half field of 4.07 to 1.58 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 152.03 | 4.55 | 4.065 | 40.74 | 6.64 | 57.66 | 3.36 | 21.79 | 2.44 |
| 2 | 238.49 | 4.55 | 2.59 | 68.03 | 8.58 | 28.43 | 5.5 | 19.42 | 2.67 |
| 3 | 389.51 | 4.55 | 1.585 | 91.76 | 11.78 | 1.5 | 2.7 | 22.37 | 2.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.683 | 9.03 | 1.48749 / 70.23 | element 1 |
| 2 | -2082.738 | 0.3 | air |  |
| 3 | 131.373 | 3 | 1.72047 / 34.71 | element 2 |
| 4 | 77.338 | 12.73 | 1.43875 / 94.66 | element 3 |
| 5 | 754.277 | d5 | air |  |
| 6 | 9590.851 | 1.9 | 1.48749 / 70.23 | element 4 |
| 7 | 38.397 | 6.7 | 1.84666 / 23.78 | element 5 |
| 8 | 54.151 | d8 | air |  |
| 9 | -110.925 | 1.7 | 1.816 / 46.62 | element 6 |
| 10 | 133.812 | 3 | 1.80809 / 22.76 | element 7 |
| 11 | 188.184 | d11 | air |  |
| 12 | 80.864 | 6.73 | 1.7495 / 35.28 | element 8 |
| 13 | -206.59 | 10.45 | air |  |
| 14 | 49.089 | 7.94 | 1.497 / 81.54 | element 9 |
| 15 | -90.388 | 1.8 | 1.8061 / 33.27 | element 10 |
| 16 | 58.845 | 0.25 | air |  |
| 17 | 34.457 | 10 | 1.8081 / 22.76 | element 11 |
| 18 | 21.652 | 6.5 | 1.43875 / 94.66 | element 12 |
| 19 | 160.185 | 3.5 | air |  |
| 20 | 72.399 | 3.74 | 1.788 / 47.37 | element 13 |
| 21 | -60.172 | 0.9 | 1.51823 / 58.9 | element 14 |
| 22 | 29.035 | 7.32 | air |  |
| 23 | -40.205 | 0.9 | 1.72916 / 54.68 | element 15 |
| 24 | -529.151 | 4.32 | air |  |
| 25 | 28.004 | 8.63 | 1.58313 / 59.38 | element 16, asphere |
| 26 | -42.075 | 2.55 | air | asphere |
| 27 | infinity | d27 | air | stop |
| 28 | 200.928 | 1 | 1.83481 / 42.73 | element 17 |
| 29 | 21.638 | 2 | 1.85478 / 24.8 | element 18 |
| 30 | 25.212 | d30 | air |  |
| 31 | -81.176 | 2.59 | 1.8061 / 33.27 | element 19 |
| 32 | -23.145 | 1 | 1.6968 / 55.53 | element 20 |
| 33 | 39.116 | d33 | air |  |
| 34 | 43.781 | 4 | 1.54814 / 45.79 | element 21 |
| 35 | -43.116 | 26.83 | air |  |
| 36 | -57.501 | 4.6 | 1.7495 / 35.28 | element 22 |
| 37 | -20.495 | 1.3 | 1.8081 / 22.76 | element 23 |
| 38 | -36.814 | 28.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | -1.00822E-05 | -3.38389E-09 | -6.53625E-11 | 7.04643E-14 |
| 26 | 0 | 5.94989E-06 | -4.70284E-09 | -8.66496E-11 | 2.20225E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.03 | mm | 0.608 | printed | TABLE-US-00049 or the text next to it |
| f_2 | focal length | position 2 | 238.49 | mm | 0.954 | printed | TABLE-US-00049 or the text next to it |
| f_3 | focal length | position 3 | 389.51 | mm | 1.56 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
