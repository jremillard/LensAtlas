# Zoom lens, 10 elements, 5.12 to 48.78 mm, f/3.31 to 5.98

- lens: US7692872B2/example-9
- source: US7692872B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 48.78
- f_number: 3.31 to 5.98
- half_field_deg: 39.87 to 4.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 10 elements and 7 aspheric surfaces. The focal length is 5.12 to 48.78 mm at
f/3.31 to 5.98, with a half field of 39.87 to 4.53 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.31 | 39.87 | 0.2 | 16.21 | 3.58 | 3.7 |
| 2 | 8.8 | 4.22 | 23.565 | 3.69 | 11.97 | 8.13 | 3.35 |
| 3 | 15.86 | 5.07 | 13.47 | 8.52 | 8.29 | 12.29 | 3.58 |
| 4 | 28.09 | 5.79 | 7.79 | 13.22 | 5.34 | 15.58 | 3.47 |
| 5 | 48.78 | 5.98 | 4.53 | 17.06 | 1.28 | 16.39 | 3.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.88 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.671 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -164.365 | d3 | air | asphere |
| 4 | -180.336 | 0.6 | 1.83215 / 52.64 | element 3 |
| 5 | 6.048 | 0.24 | 1.63494 / 23.22 | element 4 |
| 6 | 7.067 | 2.71 | air | asphere |
| 7 | -91.586 | 1.36 | 2.10225 / 16.79 | element 5 |
| 8 | -23.544 | 0.7 | 1.83481 / 42.71 | element 6 |
| 9 | 195.656 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.583 | 2.38 | 1.6935 / 53.21 | element 7, asphere |
| 12 | -19.917 | 0.1 | air | asphere |
| 13 | 5.59 | 1.46 | 1.497 / 81.54 | element 8 |
| 14 | 28.691 | 0.7 | 2.0033 / 28.27 | element 9 |
| 15 | 3.526 | d15 | air |  |
| 16 | 23.217 | 2.63 | 1.76802 / 49.24 | element 10, asphere |
| 17 | -18.513 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.29279E-06 | 8.10385E-10 | -8.17382E-11 | 3.01198E-13 |
| 6 | 0.487 | 7.46193E-05 | 7.43989E-06 | -3.77797E-07 | 5.21077E-09 |
| 9 | -2.956 | -3.42179E-04 | 1.31938E-09 | -7.1939E-09 | -3.76676E-09 |
| 11 | 0.984 | -1.22535E-03 | -3.59267E-05 | -2.57618E-06 | -2.81953E-08 |
| 12 | -9.994 | 3.06117E-04 | 4.59705E-06 | -1.85219E-06 | 2.64829E-07 |
| 16 | 0 | 6.74779E-05 | -8.77704E-07 | 0 | 0 |
| 17 | 0 | 8.71693E-05 | -3.04534E-06 | 3.89734E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.87 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.19 | mm | 0.0208 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.565 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.83 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 15.86 | mm | 0.0634 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.47 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.07 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| f_4 | focal length | position 4 | 28.09 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.79 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.95 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |
| f_5 | focal length | position 5 | 48.78 | mm | 0.195 | printed | TABLE-US-00009 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.53 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.85 | mm | 0.0244 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 4.8081), `bf_3` (calculated 5.02558), `bf_4` (calculated
  4.90607), `bf_5` (calculated 4.78392): printed BF equals the table spaces with plates in air
  (total lens length adds up); the paraxial focus of the rounded data differs slightly.
