# Zoom lens, 16 elements, 9.2 to 17.9 mm, f/4.08 to 4.12

- lens: US12461348B2/example-2
- source: US12461348B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 17.9
- f_number: 4.08 to 4.12
- half_field_deg: 64.04 to 50.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 5 aspheric surfaces. The focal length is 9.2 to 17.9 mm at f/4.08
to 4.12, with a half field of 64.04 to 50.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.2 | 4.08 | 64.04 | 24 | 2.1 | 4.14 | 0.93 |
| 2 | 16.04 | 4.08 | 53.45 | 4.83 | 3.01 | 3.23 | 13.41 |
| 3 | 17.9 | 4.12 | 50.4 | 2.21 | 3.07 | 3.17 | 16.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.964 | 2 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 17.381 | 12.97 | air | asphere |
| 3 | 38.54 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 17.838 | 8.18 | air |  |
| 5 | 35.542 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 17.493 | 9.44 | air |  |
| 7 | -32.408 | 0.8 | 1.43875 / 94.7 | element 4 |
| 8 | 29.388 | 4.33 | 1.883 / 40.8 | element 5 |
| 9 | -153.902 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 60.063 | 1.5 | 1.77047 / 29.7 | element 6 |
| 12 | 4073.289 | d12 | air |  |
| 13 | 24.469 | 0.5 | 1.8081 / 22.8 | element 7 |
| 14 | 10.086 | 6.29 | 1.8061 / 33.3 | element 8 |
| 15 | 65.185 | 0.67 | air |  |
| 16 | -92.079 | 0.5 | 2.001 / 29.1 | element 9 |
| 17 | 10.799 | 3.89 | 1.86966 / 20 | element 10 |
| 18 | 60.938 | 0.1 | air |  |
| 19 | 18.584 | 4.65 | 1.43875 / 94.7 | element 11 |
| 20 | -29.965 | 0.1 | air | asphere |
| 21 | 16.998 | 0.5 | 2.0509 / 26.9 | element 12 |
| 22 | 11.071 | 6.27 | 1.43875 / 94.7 | element 13 |
| 23 | -72.227 | 4.03 | air |  |
| 24 | 21.999 | 0.9 | 1.883 / 40.8 | element 14 |
| 25 | 16.878 | 5.45 | air |  |
| 26 | -21.844 | 1.2 | 1.854 / 40.4 | element 15, asphere |
| 27 | -29.304 | d27 | air | asphere |
| 28 | -242.542 | 7.32 | 1.497 / 81.5 | element 16 |
| 29 | -31.336 | 10.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.0512E-07 | -2.5918E-08 | 5.64585E-11 | -6.28825E-14 | 3.59492E-17 | -8.73398E-21 |
| 2 | -0.850179 | 6.50619E-06 | -3.67327E-08 | -4.18782E-11 | 3.45919E-13 | -5.82222E-16 | 3.42039E-19 |
| 20 | 0 | 1.88217E-05 | -1.07644E-07 | -8.81979E-10 | 3.51547E-12 | 2.13797E-14 | 0 |
| 26 | 0 | 1.99287E-04 | -1.86752E-06 | 9.76715E-09 | -7.11283E-11 | 4.0325E-13 | 0 |
| 27 | 0 | 2.02967E-04 | -1.31168E-06 | 1.15301E-09 | 2.03422E-11 | -3.00629E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.04 deg, position 1 | 18.9 | mm | 0.378 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.04 | mm | 0.0642 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 53.45 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.9 | mm | 0.0716 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 50.4 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 16.7392): the printed height is that without distortion.
