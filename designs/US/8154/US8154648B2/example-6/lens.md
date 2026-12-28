# Zoom lens, 8 elements, 4.79 to 26.72 mm, f/2.86 to 6.12

- lens: US8154648B2/example-6
- source: US8154648B2
- example: Example 6, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 26.72
- f_number: 2.86 to 6.12
- half_field_deg: 42.89 to 7.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 10 aspheric surfaces. The focal length is 4.79 to 26.72 mm at
f/2.86 to 6.12, with a half field of 42.89 to 7.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.79 | 2.86 | 42.89 | 19.36 | 3.29 | 2.82 |
| 2 | 9.85 | 4.08 | 21.075 | 6.97 | 6.8 | 3.61 |
| 3 | 26.72 | 6.12 | 7.875 | 0.2 | 21.94 | 2.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.513 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.575 | 1.87 | air | asphere |
| 3 | 8.31 | 1.83 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 13.07 | d4 | air | asphere |
| 5 | 5.923 | 1.72 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 77.755 | 0.1 | air | asphere |
| 7 | 7.546 | 1.41 | 1.883 / 40.76 | element 4 |
| 8 | 17.737 | 0.6 | 1.84666 / 23.78 | element 5 |
| 9 | 4.669 | 0.7 | air |  |
| 10 | 11.982 | 0.6 | 1.58313 / 59.38 | element 6 |
| 11 | -263.242 | 0.3 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -8.49 | 1.69 | 1.58313 / 59.38 | element 7 |
| 14 | -6.138 | d14 | air | asphere |
| 15 | -8.555 | 0.85 | 1.5254 / 56.25 | element 8, asphere |
| 16 | -15.738 | 0.3 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.33994E-04 | -1.09314E-05 | 5.62486E-08 |
| 2 | 0 | -6.33514E-04 | 6.19211E-05 | -1.45182E-06 |
| 3 | 0 | -1.56534E-03 | 4.77192E-05 | -5.32958E-07 |
| 4 | 0 | -1.1806E-03 | 3.31937E-05 | -3.42019E-07 |
| 5 | 0 | -3.80197E-04 | 2.27438E-06 | -4.02765E-07 |
| 6 | 0 | -1.05596E-04 | 5.81845E-06 | -5.19839E-07 |
| 11 | 0 | 9.91845E-04 | 3.99228E-06 | 7.492E-06 |
| 14 | 0 | 3.97998E-04 | 8.60846E-06 | 4.07634E-07 |
| 15 | 0 | -6.6966E-03 | 2.4583E-04 | 0 |
| 16 | 0 | -6.1493E-03 | 1.93177E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.83 | mm | 0.00732 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.89 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.85 | mm | 0.0394 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.83 | mm | 0.00732 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 26.72 | mm | 0.107 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.83 | mm | 0.0134 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 1.81235): one fb (1.83) printed for all positions; the table
  gives 1.812.
- **Doubtful value** `bf_3` (calculated 1.74592): one fb printed for all positions; the table gives
  1.746.
