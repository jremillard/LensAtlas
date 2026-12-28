# Zoom lens, 16 elements, 4.1 to 205.01 mm, f/1.85 to 4.95

- lens: US9146388B2/example-5
- source: US9146388B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 205.01
- f_number: 1.85 to 4.95
- half_field_deg: 36.17 to 0.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 16 elements and 5 aspheric surfaces. The focal length is 4.1 to 205.01 mm at
f/1.85 to 4.95, with a half field of 36.17 to 0.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.85 | 36.17 | 0.5 | 46.17 | 1.36 | 2 |
| 2 | 53.68 | 3.8 | 3.2 | 31.47 | 9.33 | 6.56 | 2.66 |
| 3 | 205.01 | 4.95 | 0.84 | 39.22 | 0.6 | 0.99 | 9.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.222 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 39.278 | 5.57 | 1.43875 / 94.9 | element 2 |
| 3 | 302.358 | 0.12 | air |  |
| 4 | 43.975 | 4.17 | 1.43875 / 94.9 | element 3 |
| 5 | 188.207 | 0.12 | air |  |
| 6 | 43.669 | 3.02 | 1.4971 / 81.6 | element 4, asphere |
| 7 | 104.636 | d7 | air |  |
| 8 | 59.65 | 0.4 | 1.95375 / 32.3 | element 5 |
| 9 | 7.154 | 4.38 | air |  |
| 10 | -27.723 | 0.35 | 1.883 / 40.8 | element 6 |
| 11 | 32.799 | 0.19 | air |  |
| 12 | 14.195 | 1.63 | 2.10205 / 16.8 | element 7 |
| 13 | 125.415 | 0.35 | 1.883 / 40.8 | element 8 |
| 14 | 23.609 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 12.547 | 3.88 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -135.531 | 0.15 | air | asphere |
| 18 | 10.103 | 2.39 | 1.4971 / 81.6 | element 10 |
| 19 | 14.67 | 0.5 | 1.84666 / 23.9 | element 11 |
| 20 | 7.97 | 0.98 | air |  |
| 21 | 9.559 | 3.4 | 1.4971 / 81.6 | element 12 |
| 22 | -18.111 | d22 | air | asphere |
| 23 | -1163.591 | 0.95 | 1.95906 / 17.5 | element 13 |
| 24 | -17.454 | 0.45 | 1.883 / 40.8 | element 14 |
| 25 | 8.855 | d25 | air |  |
| 26 | infinity | 7.5 | 1.6968 / 55.5 |  |
| 27 | infinity | 2.36 | air |  |
| 28 | 21.027 | 2.62 | 1.4971 / 81.6 | element 15, asphere |
| 29 | -6.38 | 0.45 | 2.001 / 29.1 | element 16 |
| 30 | -8.901 | 4.97 | air |  |
| 31 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.0701709 | -3.90826E-07 | -3.127E-10 | 2.28127E-14 | 0 |
| 16 | 0.372057 | -1.1105E-05 | 5.67072E-08 | 1.36918E-09 | -9.50135E-12 |
| 17 | 0 | 1.26977E-04 | 1.9863E-07 | 0 | 0 |
| 22 | -2.73027 | 9.65593E-05 | 6.44004E-07 | 0 | 0 |
| 28 | 5.77093 | -1.45305E-04 | 4.45854E-06 | -1.14937E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.42 | mm | 0.0257 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.17 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 53.68 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.42 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.2 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 205.01 | mm | 0.82 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.42 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.84 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.8517): the printed height is that without distortion.
