# Zoom lens, 13 elements, 6 to 99.98 mm, f/2.9 to 4.36

- lens: US7830612B2/example-4
- source: US7830612B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 99.98
- f_number: 2.9 to 4.36
- half_field_deg: 30.77 to 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 6 to 99.98 mm
at f/2.9 to 4.36, with a half field of 30.77 to 2.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.9 | 30.77 | 0.7 | 19.83 | 1.5 | 9.15 | 8.19 |
| 2 | 24.02 | 3.29 | 8.46 | 23.55 | 3.89 | 3.94 | 7.92 | 15.12 |
| 3 | 99.98 | 4.36 | 2.05 | 38.58 | 1.47 | 4.18 | 20.8 | 5.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.878 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 32.968 | 4.7 | 1.497 / 81.5 | element 2 |
| 3 | -111.35 | 0.1 | air |  |
| 4 | 26.866 | 2.4 | 1.60311 / 60.6 | element 3 |
| 5 | 54.549 | d5 | air |  |
| 6 | 26.963 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 6.026 | 2.6 | air |  |
| 8 | -20.552 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 23.424 | 0.4 | air |  |
| 10 | 12.212 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 39.217 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 15.113 | 2 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -110.436 | 3 | air | asphere |
| 15 | 45.026 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 11.428 | 0.27 | air |  |
| 17 | 11.905 | 2 | 1.60311 / 60.6 | element 9 |
| 18 | -19.292 | d18 | air |  |
| 19 | 25.973 | 1.2 | 1.76182 / 26.5 | element 10 |
| 20 | 30.131 | 0.6 | 1.60311 / 60.6 | element 11 |
| 21 | 9.597 | d21 | air |  |
| 22 | 18.697 | 3.2 | 1.804 / 46.6 | element 12 |
| 23 | -13.236 | 0.6 | 1.80518 / 25.4 | element 13 |
| 24 | -61.067 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1.19364 | 2.35674E-05 | -7.558E-07 | 8.6582E-08 |
| 14 | -1554.14 | -3.64989E-05 | 3.74564E-06 | 2.59198E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.96 | mm | 0.0358 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.77 deg, position 1 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.02 | mm | 0.0961 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.9 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.46 deg, position 2 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 99.98 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.05 deg, position 3 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.4174): the printed height is that without distortion.
