# Zoom lens, 21 elements, 30.42 to 180 mm, f/4 to 6.3

- lens: US11768361B2/example-7
- source: US11768361B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.42 to 180
- f_number: 4 to 6.3
- half_field_deg: 31.99 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 21 elements and 2 aspheric surfaces. The focal length is 30.42 to 180 mm at f/4 to 6.3, with a
half field of 31.99 to 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d29 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.42 | 4 | 31.99 | 0.75 | 33.63 | 8.33 | 7.36 | 12.22 |
| 2 | 63.05 | 5.6 | 18.94 | 18.81 | 16.84 | 5.8 | 15.55 | 27.1 |
| 3 | 180 | 6.3 | 6.85 | 55.75 | 2.35 | 1.5 | 36.19 | 39.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.114 | 2 | 1.71736 / 29.5 | element 1 |
| 2 | 53.75 | 9.22 | 1.497 / 81.5 | element 2 |
| 3 | 265.884 | 0.15 | air |  |
| 4 | 123.623 | 4.38 | 1.497 / 81.5 | element 3 |
| 5 | 521.726 | d5 | air |  |
| 6 | 140.486 | 1.5 | 2.001 / 29.1 | element 4 |
| 7 | 29.327 | 7.61 | air |  |
| 8 | -137.779 | 1.4 | 1.53775 / 74.7 | element 5 |
| 9 | 32.226 | 6.11 | 1.89286 / 20.4 | element 6 |
| 10 | -370.208 | 6.29 | air |  |
| 11 | -43.812 | 1.2 | 1.834 / 37.2 | element 7 |
| 12 | 2951.301 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 28.167 | 3.54 | 1.65412 / 39.7 | element 8 |
| 15 | -336.514 | 1.08 | air |  |
| 16 | 38.028 | 6.16 | 1.64769 / 33.8 | element 9 |
| 17 | -50.895 | 1 | 1.95375 / 32.3 | element 10 |
| 18 | 31.311 | 1.21 | air |  |
| 19 | 36.919 | 1.22 | 1.95375 / 32.3 | element 11 |
| 20 | 19.637 | 3.96 | 1.6935 / 50.8 | element 12 |
| 21 | -96.605 | 1.89 | air |  |
| 22 | -30.254 | 3.4 | 1.8919 / 37.1 | element 13 |
| 23 | -13.907 | 1.5 | 1.801 / 35 | element 14 |
| 24 | 375.894 | 9.32 | air |  |
| 25 | 65.535 | 4.06 | 1.58313 / 59.4 | element 15, asphere |
| 26 | -45.696 | 11.95 | air | asphere |
| 27 | 134.05 | 1.5 | 1.9165 / 31.6 | element 16 |
| 28 | 55.583 | 9.68 | 1.497 / 81.5 | element 17 |
| 29 | -26.816 | d29 | air |  |
| 30 | -772.801 | 3.88 | 2.00069 / 25.5 | element 18 |
| 31 | -38.671 | 1.35 | 1.8919 / 37.1 | element 19 |
| 32 | 60.44 | d32 | air |  |
| 33 | -34.241 | 1.5 | 1.8919 / 37.1 | element 20 |
| 34 | 608.875 | 4.28 | 1.92286 / 18.9 | element 21 |
| 35 | -90.034 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -5.95452E-07 | 5.55283E-08 | 1.28438E-10 | -2.78022E-14 | 2.32006E-15 |
| 26 | 0 | 1.68186E-05 | 6.56287E-08 | 1.50018E-10 | 4.70835E-13 | 1.81236E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.42 | mm | 0.122 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.22 | mm | 0.0489 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.99 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 63.05 | mm | 0.252 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.1 | mm | 0.108 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.94 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 180 | mm | 0.72 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.24 | mm | 0.157 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.85 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 16.9681): the table does not give the printed height at the
  printed half field.
- **Doubtful value** `ih_3` (calculated 22.1902): the printed height is that without distortion.
