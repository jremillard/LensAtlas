# Zoom lens, 16 elements, 15.45 to 33.95 mm, f/4.12

- lens: US11635602B2/table-1
- source: US11635602B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 33.95
- f_number: 4.12
- half_field_deg: 54.47 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 15.45 to 33.95 mm at f/4.12,
with a half field of 54.47 to 32.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d15 | d20 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.12 | 54.47 | 26.41 | 6.74 | 1.24 | 10.98 | 14.8 |
| 2 | 24 | 4.12 | 42.03 | 10.39 | 6.74 | 6.84 | 5.38 | 23.82 |
| 3 | 33.95 | 4.12 | 32.51 | 2.7 | 6.05 | 10.82 | 1.4 | 35.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9923.241 | 2.7 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 14.703 | 10.6 | air | asphere |
| 3 | 899.997 | 1.9 | 1.854 / 40.4 | element 2, asphere |
| 4 | 122.957 | 3.65 | air | asphere |
| 5 | -61.732 | 1.6 | 1.59522 / 67.7 | element 3 |
| 6 | 26.366 | 0.95 | air |  |
| 7 | 28.73 | 6.4 | 1.738 / 32.3 | element 4 |
| 8 | -208.248 | d8 | air |  |
| 9 | 30.242 | 0.9 | 2.0509 / 26.9 | element 5 |
| 10 | 20.499 | 4.5 | 1.57501 / 41.5 | element 6 |
| 11 | -147.123 | d11 | air |  |
| 12 | infinity | 2.15 | air | stop |
| 13 | 21.839 | 1 | 2.00069 / 25.5 | element 7 |
| 14 | 15.836 | 6.1 | 1.497 / 81.5 | element 8 |
| 15 | -108.465 | d15 | air |  |
| 16 | -71.432 | 0.85 | 2.0509 / 26.9 | element 9 |
| 17 | 42.033 | 0.4 | air |  |
| 18 | 38.196 | 5.2 | 1.84666 / 23.8 | element 10 |
| 19 | -17.398 | 0.85 | 1.8061 / 33.3 | element 11 |
| 20 | 266.087 | d20 | air |  |
| 21 | 24.975 | 8.3 | 1.43875 / 94.7 | element 12 |
| 22 | -35.552 | 0.15 | air |  |
| 23 | 40.988 | 9.5 | 1.497 / 81.5 | element 13 |
| 24 | -18.411 | 1.2 | 1.883 / 40.8 | element 14 |
| 25 | 66.884 | 3.2 | air |  |
| 26 | -156.589 | 1.8 | 1.854 / 40.4 | element 15, asphere |
| 27 | 377.843 | 3.8 | air | asphere |
| 28 | 75.939 | 4.2 | 1.5927 / 35.3 | element 16 |
| 29 | -207.444 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.83855E-05 | -5.013E-08 | 7.96652E-11 | -6.23025E-14 | 1.88081E-17 | 8.47333E-22 |
| 2 | -1 | 1.58736E-05 | 4.3253E-09 | 5.00119E-10 | -6.12663E-12 | 2.22194E-14 | -2.94801E-17 |
| 3 | 0 | -2.02409E-05 | 2.21527E-07 | -1.14895E-09 | 2.87698E-12 | -2.8004E-15 | 0 |
| 4 | 0 | -9.2868E-06 | 1.89232E-07 | -9.19105E-10 | 2.32146E-12 | -1.67719E-15 | 0 |
| 26 | 0 | -1.12632E-04 | 1.8608E-07 | 9.66878E-10 | -1.64761E-12 | 0 | 0 |
| 27 | 0 | -8.5241E-05 | 2.88773E-07 | 4.6457E-10 | -1.74093E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.8 | mm | 0.0592 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.47 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.82 | mm | 0.0953 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.03 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.39 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.51 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.817), `ih_2` (calculated 22.1719), `ih_3` (calculated
  22.2177): the printed height is that without distortion.
