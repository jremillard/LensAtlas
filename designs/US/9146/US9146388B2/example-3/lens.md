# Zoom lens, 14 elements, 4.21 to 168 mm, f/1.8 to 4.8

- lens: US9146388B2/example-3
- source: US9146388B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.21 to 168
- f_number: 1.8 to 4.8
- half_field_deg: 35.5 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.21 to 168 mm at f/1.8
to 4.8, with a half field of 35.5 to 1.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.21 | 1.8 | 35.5 | 0.55 | 45.42 | 2.32 | 2.01 |
| 2 | 31.84 | 2.7 | 5.38 | 27.68 | 13.61 | 6.03 | 2.98 |
| 3 | 168 | 4.8 | 1.02 | 39.31 | 1.6 | 1 | 8.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.218 | 1.35 | 2.00069 / 25.5 | element 1 |
| 2 | 38.736 | 4.14 | 1.43875 / 94.9 | element 2 |
| 3 | 303.565 | 0.12 | air |  |
| 4 | 45.53 | 2.93 | 1.497 / 81.5 | element 3 |
| 5 | 168.829 | 0.12 | air |  |
| 6 | 42.067 | 2.42 | 1.59522 / 67.7 | element 4 |
| 7 | 96.383 | d7 | air |  |
| 8 | 51.543 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 7.156 | 4.5 | air |  |
| 10 | -32.875 | 0.4 | 1.7725 / 49.6 | element 6 |
| 11 | 20.106 | 0.2 | air |  |
| 12 | 13.188 | 1.27 | 2.10205 / 16.8 | element 7 |
| 13 | 26.882 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 10.209 | 4.24 | 1.59522 / 67.7 | element 8, asphere |
| 16 | -88.284 | 0.15 | air | asphere |
| 17 | 11.962 | 0.65 | 2.103 / 18.1 | element 9 |
| 18 | 8.773 | 1.43 | air |  |
| 19 | 15.187 | 3.63 | 1.4971 / 81.6 | element 10 |
| 20 | -16.532 | d20 | air | asphere |
| 21 | -112.751 | 0.93 | 1.95906 / 17.5 | element 11 |
| 22 | -14.577 | 0.45 | 1.883 / 40.8 | element 12 |
| 23 | 9.087 | d23 | air |  |
| 24 | infinity | 8 | 1.90366 / 31.3 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | 20.153 | 2.56 | 1.55332 / 71.7 | element 13, asphere |
| 27 | -7.972 | 0.45 | 1.94595 / 18 | element 14 |
| 28 | -10.716 | 4.97 | air |  |
| 29 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0.0364566 | -3.7791E-05 | 1.72584E-07 | -2.71762E-10 |
| 16 | 0 | 2.06477E-04 | 1.08219E-08 | 0 |
| 20 | -1.22427 | -2.64075E-05 | 1.50935E-06 | 0 |
| 26 | -12.598 | 8.75991E-05 | -1.15266E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.21 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.42 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.5 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 31.84 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.38 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 168 | mm | 0.672 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.42 | mm | 0.084 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.02 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.85372): the printed height is that without distortion.
