# Zoom lens, 24 elements, 205 to 389.98 mm, f/4.12

- lens: US9151935B2/example-1
- source: US9151935B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 205 to 389.98
- f_number: 4.12
- half_field_deg: 6.02 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 24 elements with spherical surfaces only. The focal length is 205 to
389.98 mm at f/4.12, with a half field of 6.02 to 3.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d25 |
|---|---|---|---|---|---|---|
| 1 | 205 | 4.12 | 6.02 | 43.16 | 25.58 | 38.3 |
| 2 | 298.89 | 4.12 | 4.14 | 66.96 | 14.05 | 26.03 |
| 3 | 389.98 | 4.12 | 3.18 | 78.16 | 3.1 | 25.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.523 | 8.18 | 1.48749 / 70.2 | element 1 |
| 2 | -995.27 | 0.3 | air |  |
| 3 | 299.608 | 3.55 | 1.8061 / 33.3 | element 2 |
| 4 | 127.056 | 0.11 | air |  |
| 5 | 127.916 | 12.01 | 1.43387 / 95.1 | element 3 |
| 6 | 3689.033 | 0.6 | air |  |
| 7 | 121.187 | 11.07 | 1.497 / 81.5 | element 4 |
| 8 | 940.122 | d8 | air |  |
| 9 | 156.683 | 6.55 | 1.90366 / 31.3 | element 5 |
| 10 | -99.068 | 2.3 | 1.6968 / 55.5 | element 6 |
| 11 | 80.494 | 3.13 | air |  |
| 12 | 484.75 | 2.1 | 1.6968 / 55.5 | element 7 |
| 13 | 50.53 | 5.44 | 1.90366 / 31.3 | element 8 |
| 14 | 296.439 | 2.13 | air |  |
| 15 | -162.586 | 2 | 1.83481 / 42.7 | element 9 |
| 16 | 90.078 | 5.16 | air |  |
| 17 | -74.594 | 1.95 | 1.83481 / 42.7 | element 10 |
| 18 | 1002.741 | d18 | air |  |
| 19 | -1011.591 | 4.17 | 1.497 / 81.5 | element 11 |
| 20 | -102.784 | 0.15 | air |  |
| 21 | 166.682 | 4.46 | 1.497 / 81.5 | element 12 |
| 22 | -252.883 | 0.15 | air |  |
| 23 | 82.478 | 2.2 | 1.90366 / 31.3 | element 13 |
| 24 | 53.249 | 6.69 | 1.497 / 81.5 | element 14 |
| 25 | 1002.511 | d25 | air |  |
| 26 | -66.142 | 2 | 1.76182 / 26.5 | element 15 |
| 27 | -97.821 | 17.76 | air |  |
| 28 | 100.873 | 5.95 | 1.59282 / 68.6 | element 16 |
| 29 | -129.007 | 4.26 | air |  |
| 30 | infinity | 22.22 | air | stop |
| 31 | 139.482 | 3.17 | 1.8061 / 33.3 | element 17 |
| 32 | -139.482 | 1.55 | 1.51633 / 64.1 | element 18 |
| 33 | 58.064 | 3.26 | air |  |
| 34 | -132.762 | 1.5 | 1.6516 / 58.5 | element 19 |
| 35 | 71.537 | 3.7 | air |  |
| 36 | 81.433 | 4.06 | 1.62299 / 58.2 | element 20 |
| 37 | -120.683 | 0.15 | air |  |
| 38 | 171.142 | 3.06 | 1.62299 / 58.2 | element 21 |
| 39 | -122.747 | 1.1 | air |  |
| 40 | -65.336 | 1.6 | 1.8061 / 33.3 | element 22 |
| 41 | 425.477 | 46.14 | air |  |
| 42 | 66.116 | 7.38 | 1.57501 / 41.5 | element 23 |
| 43 | -109.03 | 2 | 1.883 / 40.8 | element 24 |
| 44 | 374.168 | 67.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205 | mm | 0.82 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.61 | mm | 0.27 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.02 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 298.89 | mm | 1.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.61 | mm | 0.27 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.14 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 389.98 | mm | 1.56 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.61 | mm | 0.27 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
