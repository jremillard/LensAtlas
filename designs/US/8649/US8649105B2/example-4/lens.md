# Zoom lens, 12 elements, 5.13 to 5.38 mm, f/3.6 to 3.7

- lens: US8649105B2/example-4
- source: US8649105B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 5.38
- f_number: 3.6 to 3.7
- half_field_deg: 33.31 to 32.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.13 to 5.38 mm
at f/3.6 to 3.7, with a half field of 33.31 to 32.96 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.6 | 33.31 | 0.6 | 5.23 | 13.56 | 10.43 | 5.13 |
| 2 | 8.34 | 4.3 | 24.92 | 2.52 | 2.82 | 8.04 | 14.5 | 6.58 |
| 3 | 48.74 | 5.45 | 4.55 | 15.42 | 0.41 | 0.19 | 23.94 | 4.99 |
| 4 | 32.24 | 5.04 | 6.85 | 13.43 | 0.65 | 0.96 | 18.88 | 9.29 |
| 5 | 5.38 | 3.7 | 32.96 | 0.45 | 4.75 | 12.86 | 11.06 | 5.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.213 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.408 | 4.2 | 1.60311 / 60.6 | element 2 |
| 3 | 218.636 | 0.1 | air |  |
| 4 | 20.336 | 3 | 1.7725 / 49.6 | element 3 |
| 5 | 75.668 | d5 | air |  |
| 6 | 5123.699 | 0.8 | 1.84954 / 40.1 | element 4 |
| 7 | 5.9 | 3.6 | air | asphere |
| 8 | -11.868 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 44.417 | 0.1 | air |  |
| 10 | 22.111 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | -29.636 | d11 | air |  |
| 12 | infinity | 8.8 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.888 | 2.3 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -82.783 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 11.031 | 0.7 | 1.84666 / 23.9 | element 8 |
| 18 | 7.42 | 0.7 | air |  |
| 19 | 28.087 | 2 | 1.55332 / 71.7 | element 9, asphere |
| 20 | -7.278 | 0.6 | 1.7725 / 49.6 | element 10 |
| 21 | -17.809 | 0.35 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 12.719 | 2.2 | 1.7725 / 49.6 | element 11 |
| 24 | 69.647 | 0.7 | 1.94595 / 18 | element 12 |
| 25 | 29.795 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.165329 | -1.83577E-05 | 0 | 0 |
| 14 | -2.27427 | 1.12081E-04 | -9.48568E-07 | -6.99943E-08 |
| 15 | 48.0045 | -4.22357E-05 | 0 | 0 |
| 19 | 28.2756 | -2.53664E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.79 | mm | 0.0272 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.31 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.34 | mm | 0.0334 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.24 | mm | 0.033 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.92 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.74 | mm | 0.195 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.65 | mm | 0.0266 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.55 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 32.24 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.95 | mm | 0.0438 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 6.85 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 5.38 | mm | 0.0215 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 6.86 | mm | 0.0274 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 32.96 deg, position 5 | 3.49 | mm | 0.0698 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.00885), `ih_2` (calculated 3.66534), `ih_4` (calculated
  3.8008), `ih_5` (calculated 3.11212): the printed height is that without distortion.
