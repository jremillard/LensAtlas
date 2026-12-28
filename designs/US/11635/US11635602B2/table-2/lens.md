# Zoom lens, 16 elements, 16.48 to 33.95 mm, f/4.12

- lens: US11635602B2/table-2
- source: US11635602B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.12
- half_field_deg: 52.7 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 16.48 to 33.95 mm at f/4.12,
with a half field of 52.7 to 32.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.12 | 52.7 | 19.85 | 1.18 | 11.17 | 10.35 |
| 2 | 24 | 4.12 | 42.03 | 8.58 | 5.79 | 5.4 | 19.54 |
| 3 | 33.95 | 4.12 | 32.51 | 2.01 | 8.47 | 1 | 33.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.36 | 2.7 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 12.588 | 9.1 | air | asphere |
| 3 | 900 | 1.9 | 1.854 / 40.4 | element 2, asphere |
| 4 | 353.481 | 4.5 | air | asphere |
| 5 | -32.58 | 1.6 | 1.53775 / 74.7 | element 3 |
| 6 | 23.969 | 1 | air |  |
| 7 | 26.882 | 5.5 | 1.72047 / 34.7 | element 4 |
| 8 | -298.569 | d8 | air |  |
| 9 | 27.007 | 0.9 | 2.0509 / 26.9 | element 5 |
| 10 | 18.371 | 4.9 | 1.57501 / 41.5 | element 6 |
| 11 | -120.739 | 6.94 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 22.071 | 1 | 2.00069 / 25.5 | element 7 |
| 14 | 15.606 | 6.1 | 1.497 / 81.5 | element 8 |
| 15 | -102.827 | d15 | air |  |
| 16 | -74.871 | 0.9 | 2.0509 / 26.9 | element 9 |
| 17 | 100.908 | 0.5 | air |  |
| 18 | 51.736 | 4.8 | 1.84666 / 23.8 | element 10 |
| 19 | -18.675 | 0.9 | 1.8061 / 33.3 | element 11 |
| 20 | 66.396 | d20 | air |  |
| 21 | 24.874 | 8.4 | 1.497 / 81.5 | element 12 |
| 22 | -39.695 | 0.15 | air |  |
| 23 | 44.117 | 8.4 | 1.497 / 81.5 | element 13 |
| 24 | -21.046 | 1.2 | 1.883 / 40.8 | element 14 |
| 25 | 169.449 | 2.35 | air |  |
| 26 | 438.588 | 1.8 | 1.854 / 40.4 | element 15, asphere |
| 27 | 50.582 | 9.1 | air | asphere |
| 28 | -540.845 | 3.9 | 1.60342 / 38 | element 16 |
| 29 | -60.381 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.32359E-05 | 1.46316E-07 | -5.6469E-10 | 1.09573E-12 | -1.05221E-15 | 4.0955E-19 |
| 2 | -1 | -1.12664E-05 | 1.61657E-07 | -4.35914E-10 | 1.02218E-11 | -8.87102E-14 | 1.76028E-16 |
| 3 | 0 | -1.52871E-06 | -5.40224E-08 | 5.97801E-10 | -2.50712E-12 | 4.0354E-15 | 0 |
| 4 | 0 | 8.88405E-06 | -2.60726E-08 | 1.08975E-10 | 1.68919E-12 | -6.74769E-16 | 0 |
| 26 | 0 | -1.62439E-04 | 6.0722E-07 | -6.82615E-10 | -1.08552E-12 | 0 | 0 |
| 27 | 0 | -1.35328E-04 | 7.80822E-07 | -1.79569E-09 | 1.61333E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.35 | mm | 0.0414 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.54 | mm | 0.0782 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.03 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.2 | mm | 0.133 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.51 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.8126), `ih_2` (calculated 22.1868), `ih_3` (calculated
  22.2122): the printed height is that without distortion.
