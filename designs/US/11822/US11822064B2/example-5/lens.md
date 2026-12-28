# Zoom lens, 16 elements, 73 to 195 mm, f/2.88

- lens: US11822064B2/example-5
- source: US11822064B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d17 | d22 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 73 | 2.88 | 16.51 | 1 | 3.53 | 38.22 | 6.3 | 10.84 | 7.73 | 19.68 | 13.79 |
| 2 | 130 | 2.88 | 9.45 | 35.2 | 24.43 | 19.02 | 4.59 | 7.58 | 11 | 12.26 | 21.21 |
| 3 | 195 | 2.88 | 6.33 | 54.28 | 36.1 | 2.39 | 9.56 | 2 | 16.58 | 4.12 | 29.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.854 | 2.9 | 1.85478 / 24.8 | element 1 |
| 2 | 76.349 | 9.34 | 1.43875 / 94.7 | element 2 |
| 3 | 2132.413 | d3 | air |  |
| 4 | 91.057 | 4.86 | 1.497 / 81.5 | element 3 |
| 5 | 669.503 | d5 | air |  |
| 6 | -312.42 | 1.5 | 1.762 / 40.1 | element 4 |
| 7 | 60.146 | 3.74 | air |  |
| 8 | -85.768 | 1.5 | 1.61772 / 49.8 | element 5 |
| 9 | 54.938 | 3.96 | 2.00069 / 25.5 | element 6 |
| 10 | 673.93 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 73.511 | 4.37 | 1.8515 / 40.8 | element 7 |
| 13 | -169.528 | 1.85 | air |  |
| 14 | -54.502 | 1.5 | 1.76182 / 26.5 | element 8 |
| 15 | 46.881 | 0.56 | air |  |
| 16 | 46.167 | 4.86 | 2.001 / 29.1 | element 9 |
| 17 | -1705.381 | d17 | air |  |
| 18 | -202.84 | 3.1 | 2.0033 / 28.3 | element 10 |
| 19 | -57.967 | 0.2 | air |  |
| 20 | 54.407 | 7.03 | 1.59522 / 67.7 | element 11 |
| 21 | -37.608 | 1.7 | 2.00069 / 25.5 | element 12 |
| 22 | 1034.169 | d22 | air |  |
| 23 | 263.032 | 3.32 | 1.92286 / 20.9 | element 13 |
| 24 | -58.168 | 1.3 | 1.8515 / 40.8 | element 14 |
| 25 | 31.744 | d25 | air |  |
| 26 | 44.566 | 9.23 | 1.48749 / 70.2 | element 15 |
| 27 | -44.338 | d27 | air |  |
| 28 | -47.76 | 1.8 | 1.7432 / 49.3 | element 16 |
| 29 | -500 | d29 | air |  |
| 30 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 31 | infinity | 6.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73 | mm | 0.292 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.51 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.45 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.33 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.0949): the printed height is that without distortion.
