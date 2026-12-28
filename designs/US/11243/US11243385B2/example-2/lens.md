# Zoom lens, 20 elements, 103 to 490 mm, f/4.6 to 7.2

- lens: US11243385B2/example-2
- source: US11243385B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 490
- f_number: 4.6 to 7.2
- half_field_deg: 11.86 to 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 20 elements with spherical surfaces only. The focal length is 103 to 490 mm at
f/4.6 to 7.2, with a half field of 11.86 to 2.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d25 | d28 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.86 | 7.56 | 27.18 | 12.74 | 15.6 | 15.53 | 14.98 | 19.04 | 19.48 |
| 2 | 225 | 5.16 | 5.49 | 70.22 | 20.78 | 21.19 | 7.14 | 7.98 | 22.53 | 14.49 | 30.43 |
| 3 | 490 | 7.2 | 2.53 | 97.56 | 1.3 | 26.16 | 2.17 | 2.3 | 28.21 | 2.5 | 61.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.358 | 7.73 | 1.497 / 81.54 | element 1 |
| 2 | 1275.564 | 0.2 | air |  |
| 3 | 135.831 | 2.7 | 1.6134 / 44.27 | element 2 |
| 4 | 64.613 | 10.4 | 1.43875 / 94.66 | element 3 |
| 5 | 613.372 | d5 | air |  |
| 6 | 677.114 | 1.5 | 1.6968 / 55.53 | element 4 |
| 7 | 59.396 | 4.31 | air |  |
| 8 | -57.692 | 1.5 | 1.497 / 81.54 | element 5 |
| 9 | 72.706 | 3.01 | 1.76182 / 26.52 | element 6 |
| 10 | 663.179 | d10 | air |  |
| 11 | 51.886 | 6.54 | 1.497 / 81.54 | element 7 |
| 12 | -93.065 | 0.2 | air |  |
| 13 | 55.544 | 5.65 | 1.5927 / 35.31 | element 8 |
| 14 | -76.962 | 1.8 | 1.95375 / 32.32 | element 9 |
| 15 | 93.608 | 5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -38.443 | 1.1 | 1.497 / 81.54 | element 10 |
| 18 | -176.882 | d18 | air |  |
| 19 | -332.898 | 4.01 | 1.68893 / 31.07 | element 11 |
| 20 | -39.041 | 0.2 | air |  |
| 21 | 109.93 | 4.88 | 1.51823 / 58.9 | element 12 |
| 22 | -35.252 | 1.3 | 2.0509 / 26.94 | element 13 |
| 23 | -212.824 | 0.2 | air |  |
| 24 | 46.37 | 3.41 | 1.497 / 81.54 | element 14 |
| 25 | infinity | d25 | air |  |
| 26 | 119.406 | 2.86 | 1.64769 / 33.79 | element 15 |
| 27 | -76.832 | 1.2 | 1.7725 / 49.6 | element 16 |
| 28 | 38.643 | d28 | air |  |
| 29 | 57.241 | 5.79 | 1.48749 / 70.23 | element 17 |
| 30 | -74.354 | d30 | air |  |
| 31 | -92.834 | 1.4 | 1.59282 / 68.63 | element 18 |
| 32 | 46.355 | 4.59 | air |  |
| 33 | -64.622 | 1.4 | 1.497 / 81.54 | element 19 |
| 34 | 61.474 | 4.87 | 1.72047 / 34.71 | element 20 |
| 35 | -208.837 | d35 | air |  |
| 36 | infinity | 1 | 1.51633 / 64.14 |  |
| 37 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.14 | mm | 0.0846 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 225 | mm | 0.9 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 32.09 | mm | 0.128 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.49 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 490 | mm | 1.96 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 63.57 | mm | 0.254 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.53 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
