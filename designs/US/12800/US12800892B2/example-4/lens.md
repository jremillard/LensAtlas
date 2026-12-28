# Zoom lens, 17 elements, 17.51 to 29.1 mm, f/2.88 to 2.89

- lens: US12800892B2/example-4
- source: US12800892B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 29.1
- f_number: 2.88 to 2.89
- half_field_deg: 45.79 to 35.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 3 aspheric surfaces. The focal length is 17.51 to 29.1 mm at f/2.88 to 2.89, with a
half field of 45.79 to 35.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 2.88 | 45.79 | 22.36 | 6.29 | 5.44 | 4.67 |
| 2 | 20 | 2.88 | 43.53 | 17.12 | 7.66 | 4.08 | 7.28 |
| 3 | 29.1 | 2.89 | 35.56 | 1.3 | 9.16 | 2.58 | 16.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.329 | 1.4 | 1.95375 / 32.3 | element 1 |
| 2 | 23.558 | 5.82 | air |  |
| 3 | 78.57 | 1.2 | 1.48749 / 70.2 | element 2 |
| 4 | 21.518 | 0.05 | 1.53344 / 52.7 | element 3 |
| 5 | 18.45 | 8.99 | air | asphere |
| 6 | -54.735 | 1.1 | 1.497 / 81.6 | element 4 |
| 7 | 136.639 | 0.12 | air |  |
| 8 | 47.103 | 4.83 | 1.95375 / 32.3 | element 5 |
| 9 | -146.332 | d9 | air |  |
| 10 | 49.001 | 2.05 | 1.7725 / 49.6 | element 6 |
| 11 | 220.527 | d11 | air |  |
| 12 | -29.277 | 0.85 | 1.6223 / 53.2 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1.13 | air | stop |
| 15 | 85.69 | 4.9 | 1.497 / 81.6 | element 8 |
| 16 | -26.257 | 0.15 | air |  |
| 17 | 35.427 | 7.61 | 1.497 / 81.6 | element 9 |
| 18 | -19.398 | 0.95 | 1.83481 / 42.7 | element 10 |
| 19 | -123.444 | 4.09 | air |  |
| 20 | -68.817 | 2.18 | 1.90366 / 31.3 | element 11 |
| 21 | -28.087 | 0.9 | 1.6134 / 44.3 | element 12 |
| 22 | 120.221 | 1.83 | air |  |
| 23 | 31.663 | 7.03 | 1.497 / 81.6 | element 13 |
| 24 | -31.663 | 0.25 | air |  |
| 25 | 28.484 | 6.49 | 1.53775 / 74.7 | element 14 |
| 26 | -33.812 | 1 | 1.83481 / 42.7 | element 15 |
| 27 | 28.124 | 5.39 | air |  |
| 28 | -16.956 | 1.7 | 1.58313 / 59.4 | element 16, asphere |
| 29 | -24.111 | d29 | air | asphere |
| 30 | -60.268 | 6.63 | 1.48749 / 70.2 | element 17 |
| 31 | -25.904 | 10.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.61047E-05 | 1.1989E-08 | -4.59302E-10 | 1.71508E-12 | -3.77878E-15 |
| 28 | 0 | 1.75135E-05 | 6.78596E-07 | -8.10492E-09 | 5.66788E-11 | -1.89397E-13 |
| 29 | 0 | 5.685E-05 | 5.16256E-07 | -3.95802E-09 | 2.012E-11 | -5.46951E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.38 | mm | 0.0415 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.79 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.38 | mm | 0.0415 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.53 deg, position 2 | 19 | mm | 0.38 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.38 | mm | 0.0415 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 35.56 deg, position 3 | 20.8 | mm | 0.416 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.0774), `ih_2` (calculated 17.444), `ih_3` (calculated
  19.7681): the printed height is that without distortion.
