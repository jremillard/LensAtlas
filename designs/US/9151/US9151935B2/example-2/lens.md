# Zoom lens, 24 elements, 205 to 389.98 mm, f/4.12

- lens: US9151935B2/example-2
- source: US9151935B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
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
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d23 |
|---|---|---|---|---|---|---|
| 1 | 205 | 4.12 | 6.02 | 48.66 | 24.19 | 37.67 |
| 2 | 294.31 | 4.12 | 4.2 | 71.41 | 13.37 | 25.75 |
| 3 | 389.98 | 4.12 | 3.18 | 83.66 | 1.97 | 24.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.326 | 8.8 | 1.48749 / 70.2 | element 1 |
| 2 | -1567.532 | 0.3 | air |  |
| 3 | 328.296 | 3.55 | 1.8061 / 33.3 | element 2 |
| 4 | 134.269 | 0.11 | air |  |
| 5 | 135.763 | 11.29 | 1.43387 / 95.1 | element 3 |
| 6 | infinity | 0.6 | air |  |
| 7 | 129.23 | 9.92 | 1.497 / 81.5 | element 4 |
| 8 | 717.102 | d8 | air |  |
| 9 | 132.013 | 6.79 | 1.90366 / 31.3 | element 5 |
| 10 | -104.139 | 2.3 | 1.6968 / 55.5 | element 6 |
| 11 | 75.596 | 3.65 | air |  |
| 12 | 784.914 | 2.1 | 1.6968 / 55.5 | element 7 |
| 13 | 55.155 | 4.94 | 1.90366 / 31.3 | element 8 |
| 14 | 333.601 | 2.2 | air |  |
| 15 | -146.679 | 2 | 1.83481 / 42.7 | element 9 |
| 16 | 82.382 | 5.54 | air |  |
| 17 | -70.878 | 1.95 | 1.83481 / 42.7 | element 10 |
| 18 | -654.155 | d18 | air |  |
| 19 | 502.523 | 4.49 | 1.59282 / 68.6 | element 11 |
| 20 | -111.266 | 0.15 | air |  |
| 21 | 88.152 | 2.2 | 1.90366 / 31.3 | element 12 |
| 22 | 50.28 | 7.88 | 1.59282 / 68.6 | element 13 |
| 23 | -534.97 | d23 | air |  |
| 24 | -66.739 | 2 | 1.61545 / 43 | element 14 |
| 25 | -363.217 | 4.29 | 1.59282 / 68.6 | element 15 |
| 26 | -113.41 | 2.09 | air |  |
| 27 | 78.698 | 7.24 | 1.59282 / 68.6 | element 16 |
| 28 | -153.527 | 10.65 | air |  |
| 29 | infinity | 19.38 | air | stop |
| 30 | 313.357 | 2.73 | 1.8061 / 33.3 | element 17 |
| 31 | -110.907 | 1.55 | 1.51633 / 64.1 | element 18 |
| 32 | 73.513 | 2.83 | air |  |
| 33 | -126.007 | 1.5 | 1.6516 / 58.5 | element 19 |
| 34 | 76.373 | 4.13 | air |  |
| 35 | 127.851 | 3.34 | 1.58913 / 61.1 | element 20 |
| 36 | -121.15 | 0.15 | air |  |
| 37 | 82.507 | 4.21 | 1.62299 / 58.2 | element 21 |
| 38 | -113.83 | 1.15 | air |  |
| 39 | -61.636 | 1.6 | 1.8061 / 33.3 | element 22 |
| 40 | 241.972 | 55.75 | air |  |
| 41 | 82.944 | 6.82 | 1.58144 / 40.8 | element 23 |
| 42 | -106.718 | 2 | 1.883 / 40.8 | element 24 |
| 43 | -397.505 | 67.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205 | mm | 0.82 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.3 | mm | 0.269 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.02 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 294.31 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.3 | mm | 0.269 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.2 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 389.98 | mm | 1.56 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.3 | mm | 0.269 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
