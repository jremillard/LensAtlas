# Zoom lens, 22 elements, 205 to 389.98 mm, f/4.12

- lens: US9151935B2/example-4
- source: US9151935B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 22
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
including the same". It has 22 elements with spherical surfaces only. The focal length is 205 to
389.98 mm at f/4.12, with a half field of 6.02 to 3.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 205 | 4.12 | 6.02 | 48.26 | 3.97 | 27.12 | 42.45 |
| 2 | 300.75 | 4.12 | 4.11 | 70.15 | 8.56 | 15.66 | 27.42 |
| 3 | 389.98 | 4.12 | 3.18 | 80.31 | 10.87 | 5.25 | 25.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 306.91 | 7.87 | 1.48749 / 70.2 | element 1 |
| 2 | -1194.116 | 0.3 | air |  |
| 3 | 238.395 | 3.55 | 1.8061 / 33.3 | element 2 |
| 4 | 112.398 | 0.75 | air |  |
| 5 | 119.342 | 11.19 | 1.43387 / 95.1 | element 3 |
| 6 | 656.834 | 0.6 | air |  |
| 7 | 113.538 | 12.03 | 1.497 / 81.5 | element 4 |
| 8 | 1176.463 | d8 | air |  |
| 9 | 328.086 | 5.48 | 1.90366 / 31.3 | element 5 |
| 10 | -94.381 | 2.3 | 1.6968 / 55.5 | element 6 |
| 11 | 60.347 | d11 | air |  |
| 12 | 72.82 | 2.1 | 1.6968 / 55.5 | element 7 |
| 13 | 36.44 | 6.51 | 1.90366 / 31.3 | element 8 |
| 14 | 111.939 | 2.01 | air |  |
| 15 | 5564.884 | 2 | 1.83481 / 42.7 | element 9 |
| 16 | 84.009 | 5.67 | air |  |
| 17 | -67.335 | 1.95 | 1.83481 / 42.7 | element 10 |
| 18 | 301.24 | d18 | air |  |
| 19 | 1269.777 | 4.63 | 1.497 / 81.5 | element 11 |
| 20 | -92.392 | 0.15 | air |  |
| 21 | 84.456 | 2.2 | 1.90366 / 31.3 | element 12 |
| 22 | 54.991 | 7.74 | 1.497 / 81.5 | element 13 |
| 23 | -300.79 | d23 | air |  |
| 24 | -56.172 | 2 | 1.76182 / 26.5 | element 14 |
| 25 | -80.018 | 0.2 | air |  |
| 26 | 73.308 | 8.99 | 1.59282 / 68.6 | element 15 |
| 27 | -148.746 | 11.02 | air |  |
| 28 | infinity | 19.88 | air | stop |
| 29 | 162.007 | 2.86 | 1.8061 / 33.3 | element 16 |
| 30 | -162.007 | 1.55 | 1.51633 / 64.1 | element 17 |
| 31 | 58.638 | 3.21 | air |  |
| 32 | -136.518 | 1.5 | 1.6516 / 58.5 | element 18 |
| 33 | 74.304 | 4.93 | air |  |
| 34 | 101.244 | 5.71 | 1.62299 / 58.2 | element 19 |
| 35 | -50.783 | 0.92 | air |  |
| 36 | -39.765 | 1.6 | 1.8061 / 33.3 | element 20 |
| 37 | -86.503 | 44.11 | air |  |
| 38 | 66.406 | 8.17 | 1.57501 / 41.5 | element 21 |
| 39 | -85.296 | 2 | 1.883 / 40.8 | element 22 |
| 40 | 901.007 | 71.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205 | mm | 0.82 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 71.26 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.02 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 300.75 | mm | 1.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.26 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.11 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 389.98 | mm | 1.56 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.26 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
