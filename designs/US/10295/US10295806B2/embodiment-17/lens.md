# Zoom lens, 21 elements, 20 to 90 mm, f/4

- lens: US10295806B2/embodiment-17
- source: US10295806B2
- example: Numerical Embodiment 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 90
- f_number: 4
- half_field_deg: 37.87 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and 2 aspheric surfaces. The focal length is 20 to 90 mm at
f/4, with a half field of 37.87 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d19 | d23 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 4 | 37.87 | 1.11 | 6.08 | 39.64 | 13.43 | 2.8 |
| 2 | 38 | 4 | 22.25 | 20.71 | 3.01 | 23.11 | 7.66 | 8.56 |
| 3 | 90 | 4 | 9.8 | 42.01 | 2.83 | 2 | 1.78 | 14.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.89 | 2.29 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 34.297 | 15.7 | air |  |
| 3 | -154.893 | 1.7 | 1.755 / 52.3 | element 2 |
| 4 | 145.54 | 1.94 | air |  |
| 5 | 66.217 | 5.19 | 1.80809 / 22.8 | element 3 |
| 6 | 216.955 | 2.54 | air |  |
| 7 | 429.636 | 4.59 | 1.59522 / 67.7 | element 4 |
| 8 | -134.83 | 8.19 | air |  |
| 9 | 75.696 | 1.4 | 1.85478 / 24.8 | element 5 |
| 10 | 40.148 | 7.1 | 1.43875 / 94.9 | element 6 |
| 11 | 927.117 | 0.2 | air |  |
| 12 | 121.317 | 3.72 | 1.497 / 81.5 | element 7 |
| 13 | -260.102 | 0.2 | air |  |
| 14 | 105.642 | 4.35 | 1.618 / 63.3 | element 8 |
| 15 | -135.913 | d15 | air |  |
| 16 | 80.065 | 1 | 2.001 / 29.1 | element 9 |
| 17 | 28.542 | 4.5 | air |  |
| 18 | -58.03 | 1 | 1.7725 / 49.6 | element 10 |
| 19 | 177.126 | d19 | air |  |
| 20 | 48.868 | 3.36 | 1.84666 / 23.8 | element 11 |
| 21 | -96.96 | 1.3 | air |  |
| 22 | -36.621 | 1 | 1.53775 / 74.7 | element 12 |
| 23 | 87.183 | d23 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | 124.261 | 4.68 | 1.59522 / 67.7 | element 13, asphere |
| 26 | -61.364 | 7.89 | air |  |
| 27 | 111.142 | 1.2 | 1.95375 / 32.3 | element 14 |
| 28 | 41.377 | 1 | air |  |
| 29 | 41.279 | 3.9 | 1.497 / 81.5 | element 15 |
| 30 | -363.703 | 0.2 | air |  |
| 31 | 482.971 | 4.91 | 1.497 / 81.5 | element 16 |
| 32 | -28.838 | d32 | air |  |
| 33 | -26.251 | 2 | 1.91082 / 35.3 | element 17 |
| 34 | -27.018 | 8.96 | air |  |
| 35 | 185.086 | 2.73 | 1.95906 / 17.5 | element 18 |
| 36 | -56.14 | 1.2 | 1.7847 / 26.3 | element 19 |
| 37 | 27.385 | 19 | air |  |
| 38 | 35.65 | 7.48 | 1.43875 / 94.9 | element 20 |
| 39 | -38.143 | 1.2 | 1.95375 / 32.3 | element 21 |
| 40 | -105.322 | 34.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.26498 | 3.69843E-07 | 9.50114E-10 | -2.62388E-12 | 5.15834E-15 | -5.81454E-18 | 3.39437E-21 | -7.97543E-25 |
| 25 | -55.3776 | -7.80282E-06 | -1.04302E-08 | -1.47914E-11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.35 | mm | 0.137 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.87 deg, position 1 | 15.55 | mm | 0.311 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.35 | mm | 0.137 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.25 deg, position 2 | 15.55 | mm | 0.311 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.35 | mm | 0.137 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.8 deg, position 3 | 15.55 | mm | 0.311 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 14.7636), `ih_2` (calculated 16.0791), `ih_3` (calculated
  16.081): the printed height is that without distortion.
