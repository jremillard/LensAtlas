# Zoom lens, 22 elements, 206 to 485.01 mm, f/4.09 to 4.1

- lens: US11860348B2/example-1
- source: US11860348B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 206 to 485.01
- f_number: 4.09 to 4.1
- half_field_deg: 6 to 2.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 206 to 485.01 mm at f/4.09 to 4.1, with a half field of 6 to 2.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 206 | 4.09 | 6 | 10.7 | 24.66 | 77.95 | 1.27 | 62.96 |
| 2 | 316.02 | 4.1 | 3.92 | 62.95 | 11.58 | 38.78 | 3.3 | 60.94 |
| 3 | 485.01 | 4.1 | 2.55 | 110.6 | 1.71 | 1 | 1 | 63.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.192 | 10.81 | 1.497 / 81.5 | element 1 |
| 2 | -1007.866 | 93.92 | air |  |
| 3 | 222.406 | 10.34 | 1.43387 / 95.1 | element 2 |
| 4 | -252.824 | 0.2 | air |  |
| 5 | -251.973 | 2.4 | 1.6134 / 44.3 | element 3 |
| 6 | 420.422 | d6 | air |  |
| 7 | 321.884 | 2.4 | 1.59175 / 43.6 | element 4 |
| 8 | 82.316 | 7.02 | air |  |
| 9 | -135.931 | 2 | 1.497 / 81.5 | element 5 |
| 10 | 529.745 | d10 | air |  |
| 11 | 126.315 | 4.22 | 1.80518 / 25.4 | element 6 |
| 12 | 3742.503 | 1.97 | air |  |
| 13 | -203.607 | 2 | 1.497 / 81.5 | element 7 |
| 14 | 221.186 | d14 | air |  |
| 15 | 80.565 | 7.57 | 1.43875 / 94.7 | element 8 |
| 16 | -400.051 | 0.2 | air |  |
| 17 | 81.828 | 4.73 | 1.43875 / 94.7 | element 9 |
| 18 | 287.027 | 25.54 | air |  |
| 19 | infinity | 5.18 | air | stop |
| 20 | 64.019 | 3.48 | 1.497 / 81.5 | element 10 |
| 21 | 134.232 | 3.04 | air |  |
| 22 | -119.502 | 2 | 1.72916 / 54.7 | element 11 |
| 23 | 47.661 | 3.68 | air |  |
| 24 | 116.667 | 1.8 | 1.72047 / 34.7 | element 12 |
| 25 | 60.414 | 6.63 | 1.497 / 81.5 | element 13 |
| 26 | -95.36 | 0.15 | air |  |
| 27 | 87.909 | 3.18 | 1.91082 / 35.3 | element 14 |
| 28 | 775.767 | 3.27 | air |  |
| 29 | -108.619 | 1.8 | 1.91082 / 35.3 | element 15 |
| 30 | 5245.315 | 0.93 | air |  |
| 31 | 69.836 | 7.58 | 1.48749 / 70.2 | element 16 |
| 32 | -64.861 | d32 | air |  |
| 33 | 66.524 | 1.8 | 1.92286 / 20.9 | element 17 |
| 34 | 44.442 | 11.14 | air |  |
| 35 | -125.659 | 1.3 | 1.59282 / 68.6 | element 18 |
| 36 | 89.736 | d36 | air |  |
| 37 | 121.24 | 6.76 | 1.6134 / 44.3 | element 19 |
| 38 | -97.863 | 0.15 | air |  |
| 39 | 82.871 | 5.36 | 1.69925 / 30.3 | element 20 |
| 40 | -360.199 | 2.06 | air |  |
| 41 | 28868.349 | 2 | 1.53775 / 74.7 | element 21 |
| 42 | 84.29 | 4.87 | air |  |
| 43 | -89.575 | 2 | 1.76385 / 48.5 | element 22 |
| 44 | 180.746 | 53.96 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 206 | mm | 0.824 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.96 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 316.02 | mm | 1.26 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.96 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.92 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 485.01 | mm | 1.94 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.96 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.55 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
