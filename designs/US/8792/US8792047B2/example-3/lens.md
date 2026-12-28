# Zoom lens, 13 elements, 5.17 to 97.78 mm, f/2.83 to 5.48

- lens: US8792047B2/example-3
- source: US8792047B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 97.78
- f_number: 2.83 to 5.48
- half_field_deg: 36.83 to 2.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 5.17 to 97.78
mm at f/2.83 to 5.48, with a half field of 36.83 to 2.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 2.83 | 36.83 | 0.7 | 25.54 | 7.5 | 4.49 | 8.16 |
| 2 | 27.25 | 3.89 | 8.09 | 27.64 | 5.38 | 2.43 | 2.96 | 17.52 |
| 3 | 97.78 | 5.48 | 2.27 | 40.81 | 1.17 | 0.75 | 24.85 | 10.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.172 | 1.8 | 2.185 / 16 | element 1 |
| 2 | 56.84 | 6.25 | 1.51633 / 64.1 | element 2 |
| 3 | -854.616 | 0.2 | air |  |
| 4 | 39.494 | 4.1 | 1.6968 / 55.5 | element 3, asphere |
| 5 | 102.106 | d5 | air |  |
| 6 | 51.319 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 10.805 | 2.1 | air |  |
| 8 | 28.962 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 9.187 | 3.6 | air |  |
| 10 | -28.257 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 68.889 | 0.2 | air |  |
| 12 | 19.863 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -111.789 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.711 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -43.324 | 2.68 | air | asphere |
| 17 | 37.856 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 9.469 | 0.5 | air |  |
| 19 | 16.758 | 0.7 | 2.00069 / 25.5 | element 10 |
| 20 | 8.484 | 2.7 | 1.72 / 50.2 | element 11 |
| 21 | -38.034 | 0.31 | air |  |
| 22 | 128.109 | 0.7 | 1.6968 / 55.5 | element 12 |
| 23 | 34.694 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 19.526 | 1.8 | 1.58313 / 59.4 | element 13 |
| 26 | -693.28 | d26 | air |  |
| 27 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.00176307 | -9.93865E-08 | -2.90526E-11 | -3.84237E-15 | -2.28856E-15 |
| 15 | -0.44224 | -8.40186E-05 | 4.16653E-07 | -7.35921E-08 | 2.12069E-09 |
| 16 | -0.000000628357 | 4.33153E-07 | 5.61637E-08 | -6.1498E-11 | -4.01133E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.04 | mm | 0.0402 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.83 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 27.25 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.4 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.09 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 97.78 | mm | 0.391 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.42 | mm | 0.0497 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.27 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.6729): the printed height is that without distortion.
