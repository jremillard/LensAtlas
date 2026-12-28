# Zoom lens, 11 elements, 100.31 to 388 mm, f/5.77 to 8.24

- lens: US12372764B2/example-1
- source: US12372764B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100.31 to 388
- f_number: 5.77 to 8.24
- half_field_deg: 12.17 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 100.31 to 388 mm at
f/5.77 to 8.24, with a half field of 12.17 to 3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100.31 | 5.77 | 12.17 | 16.89 | 41.71 | 11.14 | 18.95 | 48.26 |
| 2 | 200 | 7.17 | 6.17 | 59.69 | 26.23 | 6.27 | 11.89 | 75.67 |
| 3 | 388 | 8.24 | 3.19 | 92.8 | 3.6 | 4.09 | 2.07 | 110.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.753 | 4.61 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 156.943 | 1.9 | 1.6134 / 44.3 | element 2 |
| 4 | 53.406 | 5.96 | 1.497 / 81.5 | element 3 |
| 5 | 380.919 | d5 | air |  |
| 6 | -101.313 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 28.984 | 2.85 | 2.0509 / 26.9 | element 5 |
| 8 | 55.746 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 29.396 | 5.49 | 1.48749 / 70.2 | element 6 |
| 11 | -59.441 | 5.76 | air |  |
| 12 | -31.194 | 1.3 | 2.001 / 29.1 | element 7 |
| 13 | -75.081 | d13 | air |  |
| 14 | 415.256 | 3.5 | 1.48749 / 70.2 | element 8 |
| 15 | -30.719 | 6.37 | air |  |
| 16 | 49.641 | 3 | 1.5311 / 55.9 | element 9, asphere |
| 17 | 47.793 | d17 | air | asphere |
| 18 | -992.387 | 2.22 | 1.84666 / 23.9 | element 10 |
| 19 | -42.688 | 0.95 | 1.804 / 46.5 | element 11 |
| 20 | 39.97 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -4.71184E-05 | -1.69647E-07 | 6.4716E-10 | -6.68961E-12 | 3.22858E-14 |
| 17 | 0 | -4.13756E-05 | -1.60763E-07 | 6.71955E-10 | -4.98484E-12 | 2.62649E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.31 | mm | 0.401 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.26 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.17 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.67 | mm | 0.303 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 110.31 | mm | 0.441 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 22.2326), `ih_2` (calculated 22.2961), `ih_3` (calculated
  22.1411): the printed height is that without distortion.
