# Zoom lens, 11 elements, 4.94 to 58.17 mm, f/1.85 to 3

- lens: US7589908B2/example-1
- source: US7589908B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.94 to 58.17
- f_number: 1.85 to 3
- half_field_deg: 28.11 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.94 to 58.17 mm at
f/1.85 to 3, with a half field of 28.11 to 2.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 1.85 | 28.11 | 0.7 | 18.59 | 5.81 | 5.39 |
| 2 | 23.49 | 2.7 | 6.41 | 14.29 | 5 | 2.43 | 8.78 |
| 3 | 58.17 | 3 | 2.6 | 18.58 | 0.71 | 8.79 | 2.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.952 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 21.753 | 4.2 | 1.60311 / 60.6 | element 2 |
| 3 | -322.228 | 0.18 | air |  |
| 4 | 19.297 | 2.65 | 1.6968 / 55.5 | element 3 |
| 5 | 53.195 | d5 | air |  |
| 6 | 51.889 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.592 | 2.16 | air |  |
| 8 | -24.811 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 12.701 | 0.75 | air |  |
| 10 | 10.804 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 39.919 | d11 | air |  |
| 12 | 9.298 | 2.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | infinity | 1.3 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 47.126 | 0.6 | 1.76182 / 26.5 | element 8 |
| 16 | 9.22 | 0.26 | air |  |
| 17 | 11.034 | 2.25 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -56.284 | d18 | air |  |
| 19 | 15.643 | 2.4 | 1.804 / 46.6 | element 10 |
| 20 | -12.062 | 0.55 | 1.84666 / 23.9 | element 11 |
| 21 | -97.799 | d21 | air |  |
| 22 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.531511 | -1.75571E-04 | -2.15369E-06 | -3.16337E-08 |
| 17 | -1.7331 | -1.50969E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.55 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.11 deg, position 1 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.49 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.93 | mm | 0.0477 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.41 deg, position 2 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.17 | mm | 0.233 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.57 | mm | 0.0291 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.6 deg, position 3 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.53011): the printed height is that without distortion.
