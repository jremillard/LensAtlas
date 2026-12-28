# Zoom lens, 15 elements, 24.9 to 102.02 mm, f/3.62 to 5.82

- lens: US8134783B2/embodiment-6
- source: US8134783B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.9 to 102.02
- f_number: 3.62 to 5.82
- half_field_deg: 40.98 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 15 elements and one aspheric surface. The focal length is
24.9 to 102.02 mm at f/3.62 to 5.82, with a half field of 40.98 to 11.97 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.9 | 3.62 | 40.98 | 1.4 | 11.05 | 1.43 | 12.56 | 38.5 |
| 2 | 57.31 | 4.91 | 20.68 | 19.07 | 4.86 | 8.8 | 5.18 | 46.21 |
| 3 | 102.02 | 5.82 | 11.97 | 30.1 | 1.49 | 12.79 | 1.19 | 51.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.999 | 2 | 1.8466 / 23.4 | element 1 |
| 2 | 47.046 | 7.1 | 1.6516 / 58.5 | element 2 |
| 3 | 420.921 | 0.15 | air |  |
| 4 | 41.785 | 4.57 | 1.7725 / 49.6 | element 3 |
| 5 | 98.031 | d5 | air |  |
| 6 | 59.864 | 1.2 | 1.8061 / 40.9 | element 4 |
| 7 | 11.552 | 4.9 | air |  |
| 8 | -59.265 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 27.044 | 0.12 | air |  |
| 10 | 19.461 | 3.6 | 1.84666 / 23.8 | element 6 |
| 11 | -43.915 | 0.34 | air |  |
| 12 | -32.736 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 85.194 | d13 | air |  |
| 14 | infinity | 0.54 | air | stop |
| 15 | 25.01 | 1.1 | 1.84666 / 23.8 | element 8 |
| 16 | 14.218 | 3.5 | 1.51633 / 64.1 | element 9 |
| 17 | -103.599 | 0.15 | air |  |
| 18 | 38.687 | 2.3 | 1.713 / 53.9 | element 10 |
| 19 | -45.619 | d19 | air |  |
| 20 | -32.294 | 3.1 | 1.80518 / 25.4 | element 11 |
| 21 | -16.435 | 1.2 | 1.804 / 46.6 | element 12 |
| 22 | 172.236 | d22 | air |  |
| 23 | 49.504 | 6.9 | 1.48749 / 70.2 | element 13 |
| 24 | -28.249 | 0.15 | air |  |
| 25 | 70.619 | 5 | 1.60311 / 60.6 | element 14 |
| 26 | -41.413 | 3.29 | air |  |
| 27 | -27.525 | 1.5 | 1.84666 / 23.8 | element 15, asphere |
| 28 | -336.482 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 27 | 0 | 1.46741E-05 | -1.27914E-05 | 2.89752E-09 | -8.58172E-11 | 2.69813E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.9 | mm | 0.0996 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.98 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 57.31 | mm | 0.229 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.21 | mm | 0.185 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.68 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 102.02 | mm | 0.408 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.35 | mm | 0.205 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.97 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful values** `ih_1` (calculated 20.2333), `ih_2` (calculated 22.2506), `ih_3` (calculated
  22.2252): the printed height is that without distortion.
