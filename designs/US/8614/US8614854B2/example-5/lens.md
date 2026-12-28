# Zoom lens, 19 elements, 72.19 to 289.96 mm, f/4.11 to 5.93

- lens: US8614854B2/example-5
- source: US8614854B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.19 to 289.96
- f_number: 4.11 to 5.93
- half_field_deg: 16.68 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus". It has 19
elements with spherical surfaces only. The focal length is 72.19 to 289.96 mm at f/4.11 to 5.93,
with a half field of 16.68 to 4.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d26 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.19 | 4.11 | 16.68 | 6.94 | 25.69 | 3.62 | 18.18 | 11.59 | 3.67 | 39.233254 |
| 2 | 135 | 4.48 | 9.1 | 36.49 | 14.61 | 20.9 | 11.99 | 9.55 | 5.83 | 39.19526 |
| 3 | 289.96 | 5.93 | 4.27 | 60.94 | 1.28 | 44.6 | 1.62 | 1 | 14.4 | 39.209944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.034 | 5.54 | 1.48749 / 70.2 | element 1 |
| 2 | -199.532 | 0.15 | air |  |
| 3 | 110.703 | 6.41 | 1.43875 / 94.9 | element 2 |
| 4 | -137.971 | 2.4 | 1.6134 / 44.3 | element 3 |
| 5 | 300.064 | d5 | air |  |
| 6 | 209.232 | 3.41 | 1.80518 / 25.4 | element 4 |
| 7 | -47.67 | 1.2 | 1.713 / 53.9 | element 5 |
| 8 | 55.132 | 2.87 | air |  |
| 9 | -59.415 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 169.476 | d10 | air |  |
| 11 | 106.222 | 1.2 | 1.80518 / 25.4 | element 7 |
| 12 | 40.48 | 4.25 | 1.60311 / 60.6 | element 8 |
| 13 | -85.936 | 0.15 | air |  |
| 14 | 48.559 | 3.23 | 1.497 / 81.5 | element 9 |
| 15 | -391.738 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -39.939 | 1.2 | 1.57135 / 53 | element 10 |
| 18 | 44.627 | 2.34 | 1.84666 / 23.8 | element 11 |
| 19 | 150.152 | d19 | air |  |
| 20 | -88.602 | 2.7 | 1.7495 / 35.3 | element 12 |
| 21 | -35.619 | 0.15 | air |  |
| 22 | 94.899 | 4.87 | 1.48749 / 70.2 | element 13 |
| 23 | -29.629 | 1 | 1.84666 / 23.8 | element 14 |
| 24 | -108.948 | 0.15 | air |  |
| 25 | 54.287 | 3.31 | 1.51633 / 64.1 | element 15 |
| 26 | -164.837 | d26 | air |  |
| 27 | -124.411 | 1.1 | 1.834 / 37.2 | element 16 |
| 28 | 45.989 | 4.06 | air |  |
| 29 | 81.582 | 5.41 | 1.80518 / 25.4 | element 17 |
| 30 | -39.047 | 5.16 | air |  |
| 31 | -32.853 | 1.1 | 1.83481 / 42.7 | element 18 |
| 32 | 73.93 | d32 | air |  |
| 33 | 41.927 | 3.56 | 1.48749 / 70.2 | element 19 |
| 34 | 116.703 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.19 | mm | 0.289 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.24 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.68 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.24 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 289.96 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.24 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.27 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 21.1952), `ih_2` (calculated 22.1147): the printed height
  is that without distortion.
