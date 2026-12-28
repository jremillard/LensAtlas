# Zoom lens, 14 elements, 12.84 to 62.76 mm, f/2.06 to 4.02

- lens: US9494775B2/example-2
- source: US9494775B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.84 to 62.76
- f_number: 2.06 to 4.02
- half_field_deg: 35.53 to 10.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.84 to 62.76
mm at f/2.06 to 4.02, with a half field of 35.53 to 10.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.84 | 2.06 | 35.53 | 0.84 | 26.9 | 1.87 | 1.79 | 4.68 | 2.7 |
| 2 | 22.91 | 3.5 | 24.55 | 6.97 | 13.58 | 1.75 | 3.32 | 4.9 | 8.56 |
| 3 | 62.76 | 4.02 | 10.16 | 21.03 | 1.02 | 1.31 | 11.72 | 7.88 | 14.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.365 | 1.1 | 1.92286 / 18.9 | element 1 |
| 2 | 34.315 | 4.75 | 1.7725 / 49.6 | element 2 |
| 3 | 457.662 | d3 | air |  |
| 4 | 1719.36 | 0.75 | 1.91082 / 35.3 | element 3 |
| 5 | 13.856 | 6.56 | air |  |
| 6 | -29.218 | 0.62 | 1.713 / 53.9 | element 4 |
| 7 | 83.172 | 0.06 | air |  |
| 8 | 39.75 | 2.39 | 1.95906 / 17.5 | element 5 |
| 9 | -171.518 | d9 | air |  |
| 10 | infinity | -0.1 | air |  |
| 11 | 18.439 | 3.47 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -339.588 | 0.1 | air | asphere |
| 13 | 11.794 | 3.15 | 1.48749 / 70.2 | element 7 |
| 14 | 25.029 | 0.55 | 2.00069 / 25.5 | element 8 |
| 15 | 12.538 | 4.37 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 25.318 | 1.8 | 1.6935 / 53.2 | element 9, asphere |
| 18 | -390.423 | 1.14 | air | asphere |
| 19 | -17.856 | 0.65 | 1.80518 / 25.4 | element 10 |
| 20 | -295.01 | 3.05 | 1.48749 / 70.2 | element 11 |
| 21 | -15.006 | d21 | air |  |
| 22 | 1094.585 | 2.66 | 1.93111 / 22.6 | element 12 |
| 23 | -44.649 | 1.83 | air |  |
| 24 | -13.136 | 0.7 | 1.85135 / 40.1 | element 13, asphere |
| 25 | -27.51 | d25 | air | asphere |
| 26 | 40 | 3 | 1.52963 / 47.2 | element 14 |
| 27 | 200 | d27 | air |  |
| 28 | infinity | 1.03 | 1.51633 / 64.1 |  |
| 29 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.466436 | -1.27854E-05 | 2.55056E-08 | 0 |
| 12 | 0 | 1.21639E-05 | 5.09743E-08 | 0 |
| 17 | 0 | 1.58326E-05 | 4.66063E-07 | 3.17918E-09 |
| 18 | 0 | 5.86535E-05 | 7.68295E-07 | 1.04881E-08 |
| 24 | 0 | 3.80735E-05 | 1.93897E-06 | -1.27122E-08 |
| 25 | 0 | 1.25889E-05 | 1.2602E-06 | -9.71616E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.84 | mm | 0.0514 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.03 | mm | 0.0281 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.53 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 22.91 | mm | 0.0916 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.9 | mm | 0.0516 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.55 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 62.76 | mm | 0.251 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.88 | mm | 0.0755 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.16 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 7.85405), `ih_2` (calculated 9.9167): the printed height is
  that without distortion.
