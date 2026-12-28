# Zoom lens, 19 elements, 100 to 290 mm, f/4.66 to 5.58

- lens: US8614854B2/example-3
- source: US8614854B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 290
- f_number: 4.66 to 5.58
- half_field_deg: 12.21 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus". It has 19
elements with spherical surfaces only. The focal length is 100 to 290 mm at f/4.66 to 5.58, with a
half field of 12.21 to 4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.66 | 12.21 | 2.78 | 10.63 | 8.96 | 11.7 | 44.878298 |
| 2 | 150.01 | 4.78 | 8.21 | 32.01 | 8.9 | 15.29 | 8.45 | 43.487056 |
| 3 | 290 | 5.58 | 4.27 | 56.78 | 1.28 | 4.45 | 1.3 | 69.023187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.189 | 6.76 | 1.48749 / 70.2 | element 1 |
| 2 | 596.636 | 6.03 | air |  |
| 3 | 89.022 | 2.4 | 1.65412 / 39.7 | element 2 |
| 4 | 43.034 | 9.16 | 1.497 / 81.5 | element 3 |
| 5 | 282.939 | d5 | air |  |
| 6 | -174.38 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 45.78 | 3.23 | air |  |
| 8 | -54.505 | 1.2 | 1.63854 / 55.4 | element 5 |
| 9 | 55.262 | 3.02 | 1.84666 / 23.8 | element 6 |
| 10 | -168.683 | d10 | air |  |
| 11 | 92.709 | 4.65 | 1.497 / 81.5 | element 7 |
| 12 | -46.816 | 0.15 | air |  |
| 13 | 84.858 | 4.38 | 1.60311 / 60.6 | element 8 |
| 14 | -50.603 | 1.3 | 1.85026 / 32.3 | element 9 |
| 15 | 3552.998 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -34.063 | 1.2 | 1.70154 / 41.2 | element 10 |
| 18 | 218.901 | 2.85 | 1.80518 / 25.4 | element 11 |
| 19 | -67.95 | 21.17 | air |  |
| 20 | -226.863 | 2.81 | 1.6968 / 55.5 | element 12 |
| 21 | -47.651 | 5.94 | air |  |
| 22 | 105.921 | 4.29 | 1.60311 / 60.6 | element 13 |
| 23 | -37.342 | 1.2 | 1.84666 / 23.8 | element 14 |
| 24 | -163.376 | 0.15 | air |  |
| 25 | 51.533 | 2.47 | 1.7725 / 49.6 | element 15 |
| 26 | 216.14 | d26 | air |  |
| 27 | 134.864 | 1.2 | 1.883 / 40.8 | element 16 |
| 28 | 28.564 | 8.79 | air |  |
| 29 | -200.612 | 3.76 | 1.80518 / 25.4 | element 17 |
| 30 | -27.68 | 1.14 | air |  |
| 31 | -25.909 | 1.2 | 1.883 / 40.8 | element 18 |
| 32 | 75.617 | 0.15 | air |  |
| 33 | 46.758 | 3.37 | 1.69895 / 30.1 | element 19 |
| 34 | -543.867 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.85 | mm | 0.179 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 150.01 | mm | 0.6 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.51 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.21 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.02 | mm | 0.276 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.27 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 22.2118), `ih_3` (calculated 22.2704): the printed height
  is that without distortion.
