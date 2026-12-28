# Zoom lens, 17 elements, 15.45 to 33.95 mm, f/4.12

- lens: US11635602B2/table-3
- source: US11635602B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 33.95
- f_number: 4.12
- half_field_deg: 54.47 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 15.45 to 33.95 mm at f/4.12,
with a half field of 54.47 to 32.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d21 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.12 | 54.47 | 31.66 | 4.17 | 1.33 | 9.39 | 19.25 |
| 2 | 24 | 4.12 | 42.03 | 13.68 | 1 | 9.2 | 1.2 | 31.83 |
| 3 | 33.95 | 4.12 | 32.51 | 1.99 | 4.73 | 1.54 | 0.99 | 46.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8881.91 | 2.7 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 14.633 | 10 | air | asphere |
| 3 | 119.173 | 2 | 1.854 / 40.4 | element 2, asphere |
| 4 | 55.322 | 6.1 | air | asphere |
| 5 | -40.539 | 1.6 | 1.53775 / 74.7 | element 3 |
| 6 | 52.474 | 0.5 | air |  |
| 7 | 43.557 | 6.4 | 1.72047 / 34.7 | element 4 |
| 8 | -74.847 | d8 | air |  |
| 9 | 45.567 | 0.9 | 2.0509 / 26.9 | element 5 |
| 10 | 34.603 | 3 | 1.57501 / 41.5 | element 6 |
| 11 | -233.78 | 5.95 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 23.075 | 1 | 2.00069 / 25.5 | element 7 |
| 14 | 18.608 | 5.3 | 1.497 / 81.5 | element 8 |
| 15 | -104.424 | d15 | air |  |
| 16 | -92.808 | 0.9 | 1.90043 / 37.4 | element 9 |
| 17 | 58.221 | 2.3 | 1.64769 / 33.8 | element 10 |
| 18 | -117.213 | d18 | air |  |
| 19 | -57.54 | 3 | 1.84666 / 23.8 | element 11 |
| 20 | -19.179 | 0.9 | 1.95375 / 32.3 | element 12 |
| 21 | -402 | d21 | air |  |
| 22 | 23.177 | 8.9 | 1.497 / 81.5 | element 13 |
| 23 | -55.505 | 0.15 | air |  |
| 24 | 34.946 | 7.7 | 1.497 / 81.5 | element 14 |
| 25 | -31.01 | 1.2 | 1.883 / 40.8 | element 15 |
| 26 | 75.185 | 3.1 | air |  |
| 27 | 573.429 | 1.8 | 1.854 / 40.4 | element 16, asphere |
| 28 | 38.442 | 2.1 | air | asphere |
| 29 | 96.682 | 5.7 | 1.59551 / 39.2 | element 17 |
| 30 | -42.957 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.14504E-05 | -2.1273E-08 | 2.48071E-11 | -2.75711E-14 | 3.55721E-17 | -2.03057E-20 |
| 2 | -1 | 5.21867E-06 | 1.37128E-08 | 4.31211E-11 | 8.52116E-13 | -1.13696E-14 | 2.15479E-17 |
| 3 | 0 | -4.61176E-05 | 3.18972E-07 | -1.17323E-09 | 2.01382E-12 | -1.08423E-15 | 0 |
| 4 | 0 | -3.47158E-05 | 3.50862E-07 | -1.52193E-09 | 4.17102E-12 | -3.99915E-15 | 0 |
| 27 | 0 | -1.52167E-04 | 5.57922E-07 | -9.96814E-10 | -6.24719E-13 | 0 | 0 |
| 28 | 0 | -1.19117E-04 | 7.50662E-07 | -1.90586E-09 | 1.84128E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.25 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.47 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.83 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.03 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.78 | mm | 0.187 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.51 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 20.7978): the printed height is that without distortion.
