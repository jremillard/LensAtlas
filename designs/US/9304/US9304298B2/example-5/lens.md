# Zoom lens, 10 elements, 3.82 to 18.34 mm, f/3.95 to 5.81

- lens: US9304298B2/example-5
- source: US9304298B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 18.34
- f_number: 3.95 to 5.81
- half_field_deg: 45.21 to 10.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 9 aspheric surfaces. The focal length is 3.82 to 18.34 mm at f/3.95 to
5.81, with a half field of 45.21 to 10.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 3.95 | 45.21 | 0.45 | 9.62 | 5.16 | 2.36 | 1.63 |
| 2 | 8.37 | 5.3 | 22.84 | 4.21 | 5.86 | 1.71 | 3.86 | 3.58 |
| 3 | 18.34 | 5.81 | 10.58 | 9.17 | 0.9 | 0.9 | 4.89 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99567.235 | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 9.312 | 2.04 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.455 | 2.85 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -10.274 | d6 | air | asphere |
| 7 | -71.265 | 0.5 | 1.85075 / 40.16 | element 3, asphere |
| 8 | 4.512 | 1.11 | air | asphere |
| 9 | 24.488 | 1.9 | 1.84666 / 23.78 | element 4 |
| 10 | -6.924 | 0.5 | 1.8061 / 40.88 | element 5 |
| 11 | -1027.764 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 6.161 | 2.2 | 1.61881 / 63.85 | element 6, asphere |
| 14 | -14.534 | 2.33 | air | asphere |
| 15 | 24.464 | 0.5 | 2.001 / 29.13 | element 7 |
| 16 | 4.1 | 3.1 | 1.51633 / 64.14 | element 8 |
| 17 | -9.936 | d17 | air |  |
| 18 | -16.401 | 0.4 | 1.8061 / 40.92 | element 9 |
| 19 | 7.156 | d19 | air |  |
| 20 | 10.527 | 3 | 1.53071 / 55.69 | element 10, asphere |
| 21 | -8.654 | 1.98 | air | asphere |
| 22 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.14157E-04 | -1.06973E-06 | 3.48137E-08 | -4.7317E-10 |
| 6 | 0 | 2.1498E-04 | -5.81892E-07 | 1.89136E-08 | 0 |
| 7 | 0 | -1.37355E-03 | 3.80725E-05 | -3.71709E-06 | 1.23109E-07 |
| 8 | 0 | -1.3948E-03 | 1.07385E-05 | -1.0487E-05 | 2.59529E-07 |
| 11 | 0 | -9.67484E-04 | -8.06696E-06 | 0 | 0 |
| 13 | 0 | -4.08137E-04 | 3.32884E-06 | 0 | 0 |
| 14 | 0 | 6.6117E-04 | 4.54484E-06 | 0 | 0 |
| 20 | 0 | 7.76209E-04 | -1.1382E-05 | 8.78426E-08 | 0 |
| 21 | 0 | 2.3639E-03 | -3.72524E-05 | 2.91395E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.21 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.37 | mm | 0.0335 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.84 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.34 | mm | 0.0734 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.58 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
