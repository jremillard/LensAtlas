# Zoom lens, 11 elements, 15.4 to 58.99 mm, f/2.88 to 5.94

- lens: US8976228B2/example-1
- source: US8976228B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.4 to 58.99
- f_number: 2.88 to 5.94
- half_field_deg: 33.87 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 5 aspheric surfaces. The focal length is 15.4 to 58.99 mm at
f/2.88 to 5.94, with a half field of 33.87 to 11.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.4 | 2.88 | 33.87 | 1.1 | 20.81 | 0.5 | 11.23 | 5.41 |
| 2 | 29.4 | 4.58 | 21.48 | 4.57 | 8.26 | 2.79 | 20.69 | 4.99 |
| 3 | 58.99 | 5.94 | 11.26 | 18.67 | 0.73 | 0.81 | 33.63 | 5.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.267 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 78.618 | 0.34 | air |  |
| 3 | 91.879 | 2.4 | 1.6968 / 55.5 | element 2 |
| 4 | 695.796 | 0.15 | air |  |
| 5 | 45.705 | 2.8 | 1.7725 / 49.6 | element 3 |
| 6 | 240.673 | d6 | air |  |
| 7 | 500.72 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 14.331 | 5.29 | air | asphere |
| 9 | -74.641 | 1 | 1.7725 / 49.6 | element 5 |
| 10 | 54.944 | 0.15 | air |  |
| 11 | 22.877 | 2.2 | 1.92286 / 18.9 | element 6 |
| 12 | 66.178 | d12 | air |  |
| 13 | 14.293 | 2.45 | 1.84954 / 40.1 | element 7, asphere |
| 14 | 195.351 | 0.15 | air | asphere |
| 15 | 11.741 | 3.7 | 1.7725 / 49.6 | element 8 |
| 16 | -100.967 | 0.5 | 1.80518 / 25.4 | element 9 |
| 17 | 7.091 | 1.4 | air |  |
| 18 | -177.768 | 1.7 | 1.48749 / 70.2 | element 10 |
| 19 | -30.778 | 1 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | infinity | d21 | air |  |
| 22 | 428.83 | 4.4 | 1.6935 / 53.2 | element 11 |
| 23 | -34.989 | d23 | air | asphere |
| 24 | infinity | 1.56 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -8845.56 | 8.00299E-06 | -3.16834E-08 | -5.90488E-11 | 0 |
| 8 | 0.232817 | -3.41924E-06 | 1.27878E-07 | -1.02659E-09 | 1.45962E-12 |
| 13 | -0.000285206 | -2.69579E-05 | -2.39976E-07 | 5.1141E-09 | -6.28897E-11 |
| 14 | -328.791 | 8.60496E-06 | -8.10877E-08 | 7.39234E-10 | 0 |
| 23 | -1.09602 | -1.03709E-05 | -4.05485E-08 | 3.58272E-10 | -7.4189E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.21 | mm | 0.0328 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.87 deg, position 1 | 10.34 | mm | 0.207 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 29.4 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.48 deg, position 2 | 11.57 | mm | 0.231 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.99 | mm | 0.236 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.81 | mm | 0.0312 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.26 deg, position 3 | 11.75 | mm | 0.235 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 9.01566), `ih_2` (calculated 11.128), `ih_3` (calculated
  11.4905): the printed height is that without distortion.
