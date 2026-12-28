# Zoom lens, 21 elements, 72.11 to 193.4 mm, f/4

- lens: US8867143B2/example-1
- source: US8867143B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.11 to 193.4
- f_number: 4
- half_field_deg: 16.7 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements with spherical surfaces only. The focal length is 72.11 to
193.4 mm at f/4, with a half field of 16.7 to 6.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 72.11 | 4 | 16.7 | 2.37 | 28.82 | 16.3 |
| 2 | 131.37 | 4 | 9.35 | 31.13 | 15.21 | 1.16 |
| 3 | 193.4 | 4 | 6.38 | 42.35 | 0.95 | 4.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.925 | 2.1 | 1.69895 / 30.1 | element 1 |
| 2 | 65.156 | 0.31 | air |  |
| 3 | 66.709 | 8.35 | 1.43387 / 95.1 | element 2 |
| 4 | 1206.703 | 0.15 | air |  |
| 5 | 71.044 | 7.34 | 1.497 / 81.5 | element 3 |
| 6 | 1793.281 | d6 | air |  |
| 7 | 157.425 | 1.2 | 1.804 / 46.6 | element 4 |
| 8 | 31.727 | 6.84 | air |  |
| 9 | -134.64 | 1.25 | 1.497 / 81.5 | element 5 |
| 10 | 33.05 | 4.77 | 1.80518 / 25.4 | element 6 |
| 11 | 493.419 | 3.61 | air |  |
| 12 | -47.186 | 1.25 | 1.801 / 35 | element 7 |
| 13 | -172.301 | d13 | air |  |
| 14 | 190.401 | 4.9 | 1.6968 / 55.5 | element 8 |
| 15 | -29.377 | 1.4 | 1.83481 / 42.7 | element 9 |
| 16 | -68.103 | d16 | air |  |
| 17 | infinity | 1.4 | air | stop |
| 18 | 62.76 | 3.57 | 1.6727 / 32.1 | element 10 |
| 19 | -98.523 | 0.2 | air |  |
| 20 | 42.855 | 3.8 | 1.6968 / 55.5 | element 11 |
| 21 | 80.685 | 2.44 | air |  |
| 22 | -91.944 | 1.6 | 1.80518 / 25.4 | element 12 |
| 23 | 28.001 | 5.04 | 1.59282 / 68.6 | element 13 |
| 24 | -77.381 | 0.71 | air |  |
| 25 | 1629.791 | 1.37 | 1.84666 / 23.9 | element 14 |
| 26 | 36.519 | 3.14 | air |  |
| 27 | -64.404 | 2.05 | 1.6223 / 53.2 | element 15 |
| 28 | 31.211 | 4.32 | 1.80809 / 22.8 | element 16 |
| 29 | -119.497 | 38.39 | air |  |
| 30 | 357.537 | 5.04 | 1.72 / 50.2 | element 17 |
| 31 | -53.635 | 0.5 | air |  |
| 32 | 62.636 | 7.26 | 1.6223 / 53.2 | element 18 |
| 33 | -43.07 | 1.5 | 1.883 / 40.8 | element 19 |
| 34 | 645.292 | 2.78 | air |  |
| 35 | -131.214 | 1.5 | 1.834 / 37.2 | element 20 |
| 36 | 45.5 | 3.29 | air |  |
| 37 | 43.514 | 3.54 | 1.883 / 40.8 | element 21 |
| 38 | 96.86 | 50.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.11 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.12 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 131.37 | mm | 0.525 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.12 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.35 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 193.4 | mm | 0.774 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.12 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.38 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.1512): the printed height is that without distortion.
