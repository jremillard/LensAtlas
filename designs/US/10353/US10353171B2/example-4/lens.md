# Zoom lens, 18 elements, 24.72 to 101.89 mm, f/4.12

- lens: US10353171B2/example-4
- source: US10353171B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.89
- f_number: 4.12
- half_field_deg: 41.19 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including same". It has 18 elements and 5 aspheric surfaces. The focal length is 24.72 to 101.89 mm
at f/4.12, with a half field of 41.19 to 11.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d24 | d26 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.7 | 32.05 | 2.24 | 11.82 | 0.79 | 0.79 |
| 2 | 60.36 | 4.12 | 19.72 | 22.69 | 12.53 | 2.49 | 11.57 | 15.17 | 7.45 |
| 3 | 101.89 | 4.12 | 11.99 | 40.35 | 4.85 | 1 | 13.06 | 16.86 | 19.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 429.229 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 129.679 | 5.26 | 1.72916 / 54.7 | element 2 |
| 3 | -2279.753 | 0.15 | air |  |
| 4 | 63.144 | 6.14 | 1.72916 / 54.7 | element 3 |
| 5 | 181.719 | d5 | air |  |
| 6 | 444.999 | 1.8 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 18.334 | 12.32 | air |  |
| 8 | -28.007 | 0.9 | 1.497 / 81.5 | element 5 |
| 9 | -87.991 | 0.15 | air |  |
| 10 | 54.487 | 2.54 | 1.89286 / 20.4 | element 6 |
| 11 | 197.466 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 21.758 | 0.8 | 1.883 / 40.8 | element 7 |
| 14 | 15.435 | 8.36 | 1.58313 / 59.4 | element 8 |
| 15 | -56.674 | 0.99 | air | asphere |
| 16 | -101.283 | 0.8 | 1.762 / 40.1 | element 9 |
| 17 | 18.419 | 3.45 | 2.00069 / 25.5 | element 10 |
| 18 | 39.245 | 1.67 | air |  |
| 19 | 18.103 | 0.8 | 2.001 / 29.1 | element 11 |
| 20 | 12.952 | 9.83 | 1.53775 / 74.7 | element 12 |
| 21 | -82.34 | 0.15 | air |  |
| 22 | 76.8 | 0.8 | 1.85478 / 24.8 | element 13 |
| 23 | 28.145 | 4.03 | 1.58313 / 59.4 | element 14 |
| 24 | -50.736 | d24 | air | asphere |
| 25 | 58.045 | 0.8 | 1.5725 / 57.7 | element 15 |
| 26 | 17.128 | d26 | air |  |
| 27 | -23.79 | 1.5 | 1.58313 / 59.4 | element 16, asphere |
| 28 | -93.823 | d28 | air | asphere |
| 29 | -63.749 | 4.68 | 1.883 / 40.8 | element 17 |
| 30 | -32.022 | d30 | air |  |
| 31 | 155.829 | 1.91 | 1.83481 / 42.7 | element 18 |
| 32 | 351.247 | 14.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 6.53773E-06 | -1.12142E-08 | 2.35316E-11 | -3.77465E-14 | 2.66659E-17 |
| 15 | 0 | 1.55231E-05 | -2.87309E-08 | 2.20515E-11 | -1.77413E-13 | 0 |
| 24 | 0 | 2.54826E-05 | 5.96854E-08 | -7.03456E-10 | 1.54199E-12 | 0 |
| 27 | 0 | -4.25162E-06 | -3.98601E-07 | 1.32578E-09 | 1.61897E-12 | -9.58394E-14 |
| 28 | 0 | -3.65848E-06 | -3.41509E-07 | 2.38399E-09 | -1.18165E-11 | 1.84765E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.13 | mm | 0.0565 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 60.36 | mm | 0.241 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.13 | mm | 0.0565 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.72 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 101.89 | mm | 0.408 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.13 | mm | 0.0565 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.8037), `ih_2` (calculated 22.4738), `ih_3` (calculated
  22.4505): the printed height is that without distortion.
