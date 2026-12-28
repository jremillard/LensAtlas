# Zoom lens, 16 elements, 73 to 195 mm, f/2.88

- lens: US11822064B2/example-4
- source: US11822064B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 73 to 195
- f_number: 2.88
- half_field_deg: 16.51 to 6.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements with spherical surfaces only. The focal length is 73 to 195 mm at f/2.88, with a half
field of 16.51 to 6.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d16 | d22 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 73 | 2.88 | 16.51 | 1 | 3 | 34.13 | 6.98 | 11.62 | 12.23 | 17.6 | 13.87 |
| 2 | 130 | 2.88 | 9.45 | 13.35 | 24.57 | 17.53 | 2 | 8.23 | 15.61 | 10.95 | 20.52 |
| 3 | 195 | 2.88 | 6.33 | 21 | 37.92 | 4.18 | 2 | 2 | 21.84 | 2.52 | 28.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.312 | 2.9 | 1.85478 / 24.8 | element 1 |
| 2 | 70.088 | 10.66 | 1.43875 / 94.7 | element 2 |
| 3 | -2073.607 | d3 | air |  |
| 4 | 69.082 | 7.62 | 1.497 / 81.5 | element 3 |
| 5 | 500.594 | d5 | air |  |
| 6 | -27099.337 | 1.5 | 1.6393 / 44.9 | element 4 |
| 7 | 55.029 | 3.81 | air |  |
| 8 | -103.351 | 1.5 | 1.71999 / 50.2 | element 5 |
| 9 | 42.906 | 3.81 | 1.89286 / 20.4 | element 6 |
| 10 | 129.14 | d10 | air |  |
| 11 | 77.231 | 5.02 | 1.8515 / 40.8 | element 7 |
| 12 | -89.699 | 1.28 | air |  |
| 13 | -51.648 | 1.5 | 1.74077 / 27.8 | element 8 |
| 14 | 57.745 | 0.2 | air |  |
| 15 | 54.109 | 3.45 | 2.001 / 29.1 | element 9 |
| 16 | 234.314 | d16 | air |  |
| 17 | infinity | 2.08 | air | stop |
| 18 | -1442.673 | 3.8 | 1.90043 / 37.4 | element 10 |
| 19 | -56.569 | 0.2 | air |  |
| 20 | 44.027 | 7.02 | 1.59522 / 67.7 | element 11 |
| 21 | -43.323 | 1.7 | 2.00069 / 25.5 | element 12 |
| 22 | 300.867 | d22 | air |  |
| 23 | 387.579 | 3.63 | 1.85896 / 22.7 | element 13 |
| 24 | -38.061 | 1.3 | 1.8515 / 40.8 | element 14 |
| 25 | 30.465 | d25 | air |  |
| 26 | 58.401 | 8.23 | 1.56883 / 56.4 | element 15 |
| 27 | -40.643 | d27 | air |  |
| 28 | -50.173 | 1.8 | 1.883 / 40.8 | element 16 |
| 29 | -500 | d29 | air |  |
| 30 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 31 | infinity | 4.65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73 | mm | 0.292 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.51 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.45 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.33 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.0966): the printed height is that without distortion.
