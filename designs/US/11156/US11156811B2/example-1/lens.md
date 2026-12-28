# Zoom lens, 21 elements, 24.72 to 270 mm, f/4.12 to 6.49

- lens: US11156811B2/example-1
- source: US11156811B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 270
- f_number: 4.12 to 6.49
- half_field_deg: 38.69 to 4.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 2 aspheric surfaces. The focal length is 24.72 to 270 mm at f/4.12 to 6.49, with a
half field of 38.69 to 4.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d30 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 38.69 | 0.78 | 27.67 | 13.55 | 10.82 | 8.56 | 13.5 |
| 2 | 88.33 | 5.4 | 13.76 | 37.66 | 12.4 | 4.4 | 5.26 | 14.11 | 51 |
| 3 | 270 | 6.49 | 4.58 | 77.11 | 3.24 | 1.03 | 2.06 | 17.31 | 73.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.512 | 1.9 | 1.95375 / 32.3 | element 1 |
| 2 | 94.783 | 7.64 | 1.497 / 81.5 | element 2 |
| 3 | -280.281 | 0.15 | air |  |
| 4 | 74.183 | 5.04 | 1.497 / 81.5 | element 3 |
| 5 | 210.431 | d5 | air |  |
| 6 | 209.593 | 1.48 | 1.83481 / 42.7 | element 4 |
| 7 | 22.877 | 5.59 | air |  |
| 8 | -103.251 | 1.15 | 1.7725 / 49.6 | element 5 |
| 9 | 35.973 | 1.91 | 2.00069 / 25.5 | element 6 |
| 10 | 51.242 | 0.2 | air |  |
| 11 | 35.923 | 4.14 | 1.85478 / 24.8 | element 7 |
| 12 | -149.524 | 1.49 | air |  |
| 13 | -40.545 | 1.05 | 1.804 / 46.6 | element 8 |
| 14 | 2715.531 | d14 | air |  |
| 15 | infinity | 0.2 | air | stop |
| 16 | 61.579 | 2.82 | 1.83481 / 42.7 | element 9 |
| 17 | -93.492 | 0.15 | air |  |
| 18 | 37.023 | 4.69 | 1.497 / 81.5 | element 10 |
| 19 | -30.4 | 0.85 | 2.001 / 29.1 | element 11 |
| 20 | -83.562 | 1 | air |  |
| 21 | -511.216 | 0.86 | 2.001 / 29.1 | element 12 |
| 22 | 54.812 | 2.2 | air |  |
| 23 | -44.042 | 0.8 | 1.48749 / 70.2 | element 13 |
| 24 | 44.611 | 2.79 | 2.00069 / 25.5 | element 14 |
| 25 | -607.875 | d25 | air |  |
| 26 | 38.604 | 5.22 | 1.58313 / 59.4 | element 15, asphere |
| 27 | -38.617 | 0.18 | air | asphere |
| 28 | -1125.48 | 1 | 2.00069 / 25.5 | element 16 |
| 29 | 40.393 | 6.9 | 1.48749 / 70.2 | element 17 |
| 30 | -30.465 | d30 | air |  |
| 31 | 66.593 | 2.37 | 1.89286 / 20.4 | element 18 |
| 32 | 560.562 | 0.9 | 1.83481 / 42.7 | element 19 |
| 33 | 28.225 | d33 | air |  |
| 34 | -40.778 | 1.11 | 1.91082 / 35.3 | element 20 |
| 35 | 362.635 | 3.46 | 1.78472 / 25.7 | element 21 |
| 36 | -56.995 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 0 | -1.21184E-05 | 9.60901E-09 | 1.00214E-10 | -1.03515E-12 | 3.97208E-15 |
| 27 | 0 | 1.23845E-05 | -1.68216E-09 | 6.82894E-11 | -7.71348E-13 | 3.45382E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.69 deg, position 1 | 19.8 | mm | 0.396 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 88.33 | mm | 0.353 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.76 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 270 | mm | 1.08 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.5 | mm | 0.294 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.58 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 17.9745), `ih_2` (calculated 22.7247), `ih_3` (calculated
  22.4612): the printed height is that without distortion.
