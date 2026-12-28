# Zoom lens, 12 elements, 4.53 to 44.31 mm, f/1.85 to 2.88

- lens: US8284498B2/example-4
- source: US8284498B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 44.31
- f_number: 1.85 to 2.88
- half_field_deg: 37.49 to 4.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.53 to 44.31 mm at
f/1.85 to 2.88, with a half field of 37.49 to 4.48 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 1.85 | 37.49 | 0.68 | 21.09 | 15.74 | 5.91 | 7.07 |
| 2 | 21.95 | 2.62 | 8.99 | 21.09 | 5.35 | 5.05 | 5.51 | 13.5 |
| 3 | 44.31 | 2.88 | 4.48 | 28.26 | 2.7 | 2.35 | 3.6 | 13.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.796 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 32.207 | 6.5 | 1.60311 / 60.6 | element 2 |
| 3 | 889.522 | 0.2 | air |  |
| 4 | 32.514 | 3.26 | 1.6968 / 55.5 | element 3 |
| 5 | 89.238 | d5 | air |  |
| 6 | 70.612 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.16 | 3.96 | air |  |
| 8 | 169.349 | 0.85 | 1.8061 / 33.3 | element 5 |
| 9 | 17.698 | 2.08 | air |  |
| 10 | -27.858 | 0.8 | 1.804 / 46.6 | element 6 |
| 11 | 86.365 | 0.09 | air |  |
| 12 | 23.231 | 2.33 | 1.92286 / 18.9 | element 7 |
| 13 | -66.34 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.888 | 2.94 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -151.329 | 5.31 | air |  |
| 17 | 1337.235 | 0.8 | 1.80518 / 25.4 | element 9 |
| 18 | 14.239 | 0.19 | air |  |
| 19 | 16.466 | 2.44 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -30.911 | d20 | air |  |
| 21 | 22.924 | 2.21 | 1.6968 / 55.5 | element 11 |
| 22 | -28.432 | 0.8 | 1.84666 / 23.9 | element 12 |
| 23 | -115.18 | d23 | air |  |
| 24 | infinity | 0.19 | 1.544 / 60 |  |
| 25 | infinity | 0.26 | 1.544 / 60 |  |
| 26 | infinity | 0.8 | 1.514 / 70 |  |
| 27 | infinity | 0.19 | 1.544 / 60 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.5 | 1.49 / 70 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | -0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.46246 | 3.98811E-05 | -2.10269E-09 | 1.1402E-11 |
| 19 | -0.997784 | -4.36903E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.34 | mm | 0.0414 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.49 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.95 | mm | 0.0878 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.76 | mm | 0.067 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.99 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 44.31 | mm | 0.177 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.86 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.48 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.28917): the printed height is that without distortion.
