# Zoom lens, 15 elements, 4.79 to 92.89 mm, f/2.87 to 5.6

- lens: US7830612B2/example-2
- source: US7830612B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 92.89
- f_number: 2.87 to 5.6
- half_field_deg: 38.8 to 2.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 4.79 to 92.89
mm at f/2.87 to 5.6, with a half field of 38.8 to 2.37 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 2.87 | 38.8 | 0.94 | 25.04 | 11.13 | 0.9 | 1.02 | 7 |
| 2 | 15.11 | 3.87 | 14.29 | 19.83 | 9.01 | 4.96 | 3.9 | 5.28 | 11.41 |
| 3 | 92.89 | 5.6 | 2.37 | 45.8 | 0.9 | 1.09 | 14.1 | 7.65 | 8.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.617 | 1.03 | 1.8061 / 33.3 | element 1 |
| 2 | 37.299 | 5.56 | 1.497 / 81.5 | element 2 |
| 3 | 3046.357 | 0.19 | air |  |
| 4 | 39.377 | 3.98 | 1.60311 / 60.6 | element 3 |
| 5 | 205.617 | d5 | air |  |
| 6 | 45.387 | 0.99 | 1.883 / 40.8 | element 4 |
| 7 | 10.767 | 2.51 | air |  |
| 8 | 41.964 | 1.02 | 1.804 / 46.6 | element 5 |
| 9 | 9.99 | 3.45 | air |  |
| 10 | -21.358 | 1.02 | 1.7495 / 35.3 | element 6 |
| 11 | -105.249 | 0.19 | air |  |
| 12 | 22.078 | 1.98 | 1.92286 / 18.9 | element 7 |
| 13 | -695.286 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.158 | 3.27 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -124.109 | 1.53 | air |  |
| 17 | 26.401 | 1.48 | 1.71999 / 50.2 | element 9 |
| 18 | 14.051 | 1.8 | air |  |
| 19 | 20.381 | 1.91 | 2.0033 / 28.3 | element 10 |
| 20 | 8.538 | 2 | 1.60311 / 60.6 | element 11 |
| 21 | -35.125 | d21 | air |  |
| 22 | 36.376 | 2.31 | 1.80518 / 25.4 | element 12 |
| 23 | 26.373 | 1.16 | 1.60311 / 60.6 | element 13 |
| 24 | 14.969 | d24 | air |  |
| 25 | 15.688 | 4.5 | 1.58313 / 59.4 | element 14 |
| 26 | -10.529 | 1.56 | 1.60342 / 38 | element 15 |
| 27 | -35.467 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.191328 | -8.66915E-05 | -5.46115E-07 | 2.82575E-08 | -1.01872E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.07 | mm | 0.0363 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.11 | mm | 0.0604 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.48 | mm | 0.0539 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.29 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 92.89 | mm | 0.372 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.26 | mm | 0.0464 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.37 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.69316): the printed height is that without distortion.
