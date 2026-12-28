# Zoom lens, 19 elements, 72.19 to 290.31 mm, f/4.28 to 5.94

- lens: US8976271B2/example-6
- source: US8976271B2
- example: Numerical Example 6, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.19 to 290.31
- f_number: 4.28 to 5.94
- half_field_deg: 16.68 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 19 elements with spherical surfaces only. The focal length is 72.19 to 290.31 mm at f/4.28 to
5.94, with a half field of 16.68 to 4.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.19 | 4.28 | 16.68 | 3.28 | 25.74 | 5.86 | 18.36 | 13.57 | 42.58 |
| 2 | 135.01 | 4.75 | 9.1 | 32.82 | 13.79 | 23.88 | 12.28 | 11.99 | 44.16 |
| 3 | 290.31 | 5.94 | 4.26 | 57.26 | 1.08 | 44.4 | 4.46 | 0.99 | 55.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.784 | 6.02 | 1.48749 / 70.2 | element 1 |
| 2 | 737.461 | 0.18 | air |  |
| 3 | 102.717 | 2.1 | 1.6134 / 44.3 | element 2 |
| 4 | 45.455 | 9.1 | 1.497 / 81.5 | element 3 |
| 5 | 2528.799 | d5 | air |  |
| 6 | -165.094 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 55.232 | 3.29 | air |  |
| 8 | -45.986 | 1.2 | 1.63854 / 55.4 | element 5 |
| 9 | 53.394 | 2.97 | 1.84666 / 23.8 | element 6 |
| 10 | -414.048 | d10 | air |  |
| 11 | 344.048 | 4.25 | 1.497 / 81.5 | element 7 |
| 12 | -42.005 | 0.15 | air |  |
| 13 | 66.804 | 4.35 | 1.58913 / 61.1 | element 8 |
| 14 | -42.512 | 1.2 | 1.85026 / 32.3 | element 9 |
| 15 | -264.354 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -48.251 | 1.2 | 1.70154 / 41.2 | element 10 |
| 18 | 40.61 | 3.94 | 1.80518 / 25.4 | element 11 |
| 19 | -169.835 | d19 | air |  |
| 20 | -249.784 | 2.8 | 1.6968 / 55.5 | element 12 |
| 21 | -83.232 | 0.15 | air |  |
| 22 | 181.284 | 5.19 | 1.60311 / 60.6 | element 13 |
| 23 | -30.728 | 1.25 | 1.84666 / 23.8 | element 14 |
| 24 | -127.921 | 0.15 | air |  |
| 25 | 99.327 | 2.35 | 1.7725 / 49.6 | element 15 |
| 26 | -130.324 | d26 | air |  |
| 27 | 74.93 | 1.2 | 1.883 / 40.8 | element 16 |
| 28 | 29.783 | 3.57 | air |  |
| 29 | -112.308 | 2.85 | 1.80518 / 25.4 | element 17 |
| 30 | -31.068 | 4.56 | air |  |
| 31 | -26.035 | 1.25 | 1.883 / 40.8 | element 18 |
| 32 | infinity | 2.75 | air |  |
| 33 | 56.384 | 3.69 | 1.69895 / 30.1 | element 19 |
| 34 | 967.801 | d34 | air |  |
| 35 | infinity | 1.13 | 1.51633 / 64.2 |  |
| 36 | infinity | 0.2 | air |  |
| 37 | infinity | 0.4 | 1.51633 / 64.2 |  |
| 38 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.19 | mm | 0.289 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41 | mm | 0.0361 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.68 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 135.01 | mm | 0.54 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.41 | mm | 0.0675 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 290.31 | mm | 1.16 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.41 | mm | 0.145 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.26 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.9318), `ih_3` (calculated 22.2938): the printed height
  is that without distortion.
