# Zoom lens, 22 elements, 205.01 to 389.96 mm, f/4.1

- lens: US11860348B2/example-7
- source: US11860348B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 205.01 to 389.96
- f_number: 4.1
- half_field_deg: 6.02 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 205.01 to 389.96 mm at f/4.1, with a half field of 6.02 to 3.18
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 205.01 | 4.1 | 6.02 | 2.25 | 7.2 | 45.56 | 3.09 | 72.56 |
| 2 | 281.28 | 4.1 | 4.4 | 27.33 | 3.69 | 23.99 | 4.83 | 70.82 |
| 3 | 389.96 | 4.1 | 3.18 | 52.64 | 1 | 1.37 | 3.08 | 72.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 400 | 5.6 | 1.59349 / 67 | element 1 |
| 2 | infinity | 0.3 | air |  |
| 3 | 154.576 | 9.97 | 1.43387 / 95.1 | element 2 |
| 4 | -1622.495 | 43.14 | air |  |
| 5 | 122.825 | 9.47 | 1.43875 / 94.7 | element 3 |
| 6 | -328.709 | 2.4 | 1.6134 / 44.3 | element 4 |
| 7 | 126.402 | d7 | air |  |
| 8 | 129.51 | 3.49 | 1.48749 / 70.2 | element 5 |
| 9 | 209.619 | 6.88 | air |  |
| 10 | 147.953 | 1.8 | 1.54072 / 47.2 | element 6 |
| 11 | 48.454 | 7.56 | air |  |
| 12 | -127.286 | 1.7 | 1.53775 / 74.7 | element 7 |
| 13 | 218.082 | d13 | air |  |
| 14 | 70.892 | 3.96 | 1.85478 / 24.8 | element 8 |
| 15 | 213.26 | 3.27 | air |  |
| 16 | -134.064 | 1.8 | 1.59282 / 68.6 | element 9 |
| 17 | 155.534 | d17 | air |  |
| 18 | 115.739 | 4.42 | 1.497 / 81.5 | element 10 |
| 19 | -428.709 | 0.14 | air |  |
| 20 | 58.479 | 5.23 | 1.497 / 81.5 | element 11 |
| 21 | 233.567 | 19.97 | air |  |
| 22 | infinity | 0.01 | air | stop |
| 23 | 90.337 | 2.91 | 1.497 / 81.5 | element 12 |
| 24 | 205.595 | 1.25 | air |  |
| 25 | -978.689 | 2 | 1.8707 / 40.7 | element 13 |
| 26 | 56.242 | 2.53 | air |  |
| 27 | 92.105 | 1.8 | 1.92286 / 20.9 | element 14 |
| 28 | 64.222 | 5.6 | 1.497 / 81.5 | element 15 |
| 29 | -136.344 | 0.15 | air |  |
| 30 | 96.638 | 2.69 | 1.90366 / 31.3 | element 16 |
| 31 | 330.341 | 0.96 | air |  |
| 32 | 53.9 | 3.96 | 1.48749 / 70.2 | element 17 |
| 33 | 162.524 | d33 | air |  |
| 34 | -674.987 | 3.17 | 1.85478 / 24.8 | element 18 |
| 35 | -68.844 | 1.3 | 1.7495 / 35.3 | element 19 |
| 36 | 60.778 | d36 | air |  |
| 37 | 123.6 | 1.98 | 1.497 / 81.5 | element 20 |
| 38 | 66.985 | 9.94 | air |  |
| 39 | 77.72 | 7.14 | 1.6134 / 44.3 | element 21 |
| 40 | -111.444 | 15.91 | air |  |
| 41 | -89.491 | 1.98 | 1.497 / 81.5 | element 22 |
| 42 | 156.732 | 39.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205.01 | mm | 0.82 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.99 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.02 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 281.28 | mm | 1.13 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.99 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.4 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 389.96 | mm | 1.56 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.99 | mm | 0.195 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
