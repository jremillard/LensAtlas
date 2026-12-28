# Zoom lens, 17 elements, 18.09 to 88.13 mm, f/3.77 to 4.12

- lens: US10295806B2/embodiment-19
- source: US10295806B2
- example: Numerical Embodiment 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.09 to 88.13
- f_number: 3.77 to 4.12
- half_field_deg: 39.29 to 9.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 18.09 to 88.13
mm at f/3.77 to 4.12, with a half field of 39.29 to 9.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.09 | 3.77 | 39.29 | 44.48 | 0.94 | 18.79 | 5.93 | 2.89 |
| 2 | 37.67 | 4.12 | 21.45 | 22.9 | 8.35 | 10.11 | 4.43 | 27.24 |
| 3 | 88.13 | 4.12 | 9.53 | 1.31 | 24.67 | 1.93 | 9.22 | 35.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.702 | 2.53 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 29.022 | 22.73 | air |  |
| 3 | -89.939 | 1.8 | 1.801 / 35 | element 2 |
| 4 | 66.192 | 0.17 | air |  |
| 5 | 62.847 | 5.68 | 1.95906 / 17.5 | element 3 |
| 6 | 183.16 | d6 | air |  |
| 7 | 166.621 | 1.66 | 1.92286 / 18.9 | element 4 |
| 8 | 49.79 | 5.06 | 1.804 / 46.6 | element 5 |
| 9 | -120.403 | 0.17 | air |  |
| 10 | 66.654 | 3.93 | 1.59522 / 67.7 | element 6 |
| 11 | -195.409 | 0.17 | air |  |
| 12 | 45.207 | 4.44 | 1.497 / 81.5 | element 7 |
| 13 | -786.17 | d13 | air |  |
| 14 | infinity | 1.5 | air |  |
| 15 | -69.607 | 0.81 | 1.7725 / 49.6 | element 8 |
| 16 | 36.952 | 2.32 | air |  |
| 17 | -39.631 | 0.82 | 1.816 / 46.6 | element 9 |
| 18 | 36.997 | 2.84 | 1.92286 / 18.9 | element 10 |
| 19 | -190.184 | 2.4 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 56.892 | 0.91 | 1.77377 / 47.2 | element 11 |
| 22 | 21.416 | 5.84 | 1.53775 / 74.7 | element 12 |
| 23 | -55.593 | 0.17 | air |  |
| 24 | 28.671 | 3.91 | 1.4971 / 81.6 | element 13, asphere |
| 25 | -135.524 | d25 | air | asphere |
| 26 | 100.833 | 3.59 | 1.6779 / 50.7 | element 14 |
| 27 | -42.974 | 0.38 | air |  |
| 28 | -83.876 | 0.97 | 1.65412 / 39.7 | element 15 |
| 29 | 20.466 | d29 | air |  |
| 30 | 61.493 | 6.38 | 1.497 / 81.5 | element 16 |
| 31 | -45.013 | 0.17 | air |  |
| 32 | -56.595 | 1.3 | 1.8 / 29.8 | element 17 |
| 33 | -142.912 | 36.05 | air |  |
| 34 | infinity | 2.39 | 1.51633 / 64.1 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.15206 | 1.33089E-06 | -3.38383E-10 | 1.34709E-13 |
| 24 | 0.865366 | -3.98379E-06 | -1.55066E-08 | 2.49943E-11 |
| 25 | -134.843 | 1.97851E-06 | 8.22794E-09 | 1.23339E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.09 | mm | 0.0724 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 38.62 | mm | 0.154 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.29 deg, position 1 | 14.8 | mm | 0.296 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 37.67 | mm | 0.151 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 38.62 | mm | 0.154 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.45 deg, position 2 | 14.8 | mm | 0.296 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 88.13 | mm | 0.353 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 38.62 | mm | 0.154 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.53 deg, position 3 | 14.8 | mm | 0.296 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 14.2641), `ih_3` (calculated 15.1524): the printed height
  is that without distortion.
