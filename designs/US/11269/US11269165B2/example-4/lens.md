# Zoom lens, 16 elements, 24.72 to 82.45 mm, f/3.53 to 5.88

- lens: US11269165B2/example-4
- source: US11269165B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 82.45
- f_number: 3.53 to 5.88
- half_field_deg: 38.53 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 16 elements and 3 aspheric surfaces. The focal length is 24.72 to 82.45 mm at f/3.53
to 5.88, with a half field of 38.53 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 3.53 | 38.53 | 0.7 | 18.27 | 0.8 | 14.16 |
| 2 | 47.47 | 4.79 | 24.5 | 12.43 | 7.26 | 3.83 | 25.46 |
| 3 | 82.45 | 5.88 | 14.7 | 29.49 | 1.8 | 11.12 | 32.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.474 | 5.85 | 1.497 / 81.5 | element 1 |
| 2 | -681.696 | d2 | air |  |
| 3 | 41.73 | 1.1 | 2.0509 / 26.9 | element 2 |
| 4 | 16.292 | 8.08 | air |  |
| 5 | -42.296 | 0.9 | 1.59522 / 67.7 | element 3 |
| 6 | 18.502 | 5.72 | 1.85478 / 24.8 | element 4 |
| 7 | -73.854 | 1.74 | air |  |
| 8 | -26.626 | 1 | 2.0509 / 26.9 | element 5 |
| 9 | -48.961 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 27.935 | 2.2 | 1.72916 / 54.7 | element 6 |
| 12 | 87061.983 | 1.42 | air |  |
| 13 | -24.946 | 0.7 | 1.70154 / 41.2 | element 7 |
| 14 | -48.103 | 3.3 | air |  |
| 15 | 20.111 | 0.7 | 1.834 / 37.2 | element 8 |
| 16 | 14.032 | 4.79 | 1.53775 / 74.7 | element 9 |
| 17 | -54.203 | 6.06 | air |  |
| 18 | 50.009 | 4.7 | 1.61881 / 63.9 | element 10, asphere |
| 19 | -17.299 | 0.8 | 2.0509 / 26.9 | element 11 |
| 20 | -25.498 | 2.5 | air |  |
| 21 | -94.397 | 0.7 | 1.90525 / 35 | element 12 |
| 22 | 29.85 | 4.79 | air |  |
| 23 | -44.85 | 1.8 | 1.85135 / 40.1 | element 13, asphere |
| 24 | -10849.867 | d24 | air | asphere |
| 25 | 83.939 | 2.03 | 1.84666 / 23.8 | element 14 |
| 26 | 9244.03 | 0.15 | air |  |
| 27 | 130.012 | 2.94 | 1.84666 / 23.8 | element 15 |
| 28 | -82.622 | 1.5 | air |  |
| 29 | -37.135 | 1.6 | 1.60311 / 60.6 | element 16 |
| 30 | 461.088 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -4.15939E-05 | -7.39851E-08 | -6.80207E-10 | 2.30836E-11 | -1.37492E-13 |
| 23 | 0 | -2.36326E-04 | 9.85518E-07 | -3.06037E-09 | -5.9574E-11 | -5.35489E-14 |
| 24 | 0 | -2.05968E-04 | 1.36386E-06 | -7.52157E-09 | 6.50764E-13 | 7.19143E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.16 | mm | 0.0566 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.53 deg, position 1 | 19.69 | mm | 0.394 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 47.47 | mm | 0.19 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.46 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.52 | mm | 0.13 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.7 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 18.4301), `ih_2` (calculated 22.1513), `ih_3` (calculated
  22.8784): the printed height is that without distortion.
