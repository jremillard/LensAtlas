# Zoom lens, 12 elements, 15.51 to 43.48 mm, f/3.64 to 6.5

- lens: US11131829B2/example-2
- source: US11131829B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.51 to 43.48
- f_number: 3.64 to 6.5
- half_field_deg: 41.38 to 17.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements and 3 aspheric surfaces. The focal length is 15.51 to 43.48 mm at f/3.64 to 6.5, with a
half field of 41.38 to 17.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.51 | 3.64 | 41.38 | 20.69 | 1.29 | 1 | 11.49 |
| 2 | 28 | 4.94 | 26.01 | 7.29 | 2.68 | 3.38 | 17.56 |
| 3 | 43.48 | 6.5 | 17.44 | 0.95 | 2.27 | 5.96 | 25.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.696 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 10.363 | 6.93 | air |  |
| 3 | -68.591 | 0.8 | 1.7725 / 49.5 | element 2 |
| 4 | 25.84 | 0.8 | air | asphere |
| 5 | 28.152 | 2.51 | 1.84666 / 23.8 | element 3 |
| 6 | 178.156 | d6 | air |  |
| 7 | 11.677 | 3.28 | 1.55332 / 71.7 | element 4, asphere |
| 8 | -54.331 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 10.499 | 2.73 | 1.497 / 81.5 | element 5 |
| 11 | -1879.96 | 0.6 | 1.8515 / 40.8 | element 6 |
| 12 | 8.434 | 1.95 | air |  |
| 13 | 39.927 | 1.84 | 1.6134 / 44.3 | element 7 |
| 14 | -77.117 | d14 | air |  |
| 15 | 12.176 | 2.54 | 1.497 / 81.5 | element 8 |
| 16 | -41.029 | d16 | air |  |
| 17 | 84.79 | 0.6 | 1.734 / 51.5 | element 9 |
| 18 | 10.31 | 1.63 | air |  |
| 19 | 25.892 | 3.59 | 1.51823 / 58.9 | element 10 |
| 20 | -10.209 | 0.7 | 1.8515 / 40.8 | element 11 |
| 21 | 187.725 | 4.26 | air |  |
| 22 | 100.265 | 2.59 | 2.00069 / 25.5 | element 12 |
| 23 | -81.197 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.4525E-05 | -8.5425E-08 | -6.17411E-10 | -9.86572E-13 |
| 7 | 0 | -5.29787E-05 | 4.51842E-08 | -7.65427E-09 | 8.8241E-11 |
| 8 | 0 | 2.61593E-05 | 2.85787E-07 | -8.4747E-09 | 1.13957E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.51 | mm | 0.062 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.49 | mm | 0.046 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.38 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.56 | mm | 0.0702 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.01 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.48 | mm | 0.174 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.24 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.44 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9666), `ih_3` (calculated 14.0167): the printed height
  is that without distortion.
