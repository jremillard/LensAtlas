# Zoom lens, 20 elements, 24.72 to 270 mm, f/4.12 to 6.4

- lens: US11156811B2/example-3
- source: US11156811B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 270
- f_number: 4.12 to 6.4
- half_field_deg: 37.25 to 4.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
20 elements and 2 aspheric surfaces. The focal length is 24.72 to 270 mm at f/4.12 to 6.4, with a
half field of 37.25 to 4.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.25 | 1.05 | 27.43 | 12.25 | 7.38 | 14.36 | 12.42 |
| 2 | 85 | 5.66 | 14.28 | 40.47 | 11.4 | 4.41 | 5.86 | 15.88 | 44.64 |
| 3 | 270 | 6.4 | 4.58 | 80.95 | 2.92 | 1.89 | 1.5 | 20.25 | 65.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.716 | 2 | 1.90366 / 31.3 | element 1 |
| 2 | 92.911 | 7.62 | 1.497 / 81.5 | element 2 |
| 3 | -407.317 | 0.15 | air |  |
| 4 | 76.967 | 5.97 | 1.48749 / 70.2 | element 3 |
| 5 | 412.709 | d5 | air |  |
| 6 | 240.416 | 1.51 | 2.001 / 29.1 | element 4 |
| 7 | 24.676 | 5.15 | air |  |
| 8 | -68.764 | 1.4 | 1.60311 / 60.6 | element 5 |
| 9 | 26.617 | 5.27 | 1.92286 / 20.9 | element 6 |
| 10 | -223.591 | 1.78 | air |  |
| 11 | -35.544 | 1.13 | 1.76385 / 48.5 | element 7 |
| 12 | -161.627 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 31.089 | 3.37 | 1.71736 / 29.5 | element 8 |
| 15 | -196.005 | 0.2 | air |  |
| 16 | 24.797 | 3.84 | 1.59551 / 39.2 | element 9 |
| 17 | -231.768 | 0.95 | 2.001 / 29.1 | element 10 |
| 18 | 25.526 | 1.68 | air |  |
| 19 | 43.467 | 0.9 | 2.00069 / 25.5 | element 11 |
| 20 | 20.795 | 4.29 | 1.762 / 40.1 | element 12 |
| 21 | -81.875 | 1.84 | air |  |
| 22 | -29.622 | 1.05 | 2.001 / 29.1 | element 13 |
| 23 | -105.619 | d23 | air |  |
| 24 | 45.337 | 4.43 | 1.58313 / 59.4 | element 14, asphere |
| 25 | -46.205 | 0.2 | air | asphere |
| 26 | -139.129 | 1.23 | 1.85478 / 24.8 | element 15 |
| 27 | 286.814 | 5.7 | 1.497 / 81.5 | element 16 |
| 28 | -24.254 | d28 | air |  |
| 29 | -599.361 | 3.41 | 1.84666 / 23.8 | element 17 |
| 30 | -73.676 | 1 | 1.54814 / 45.8 | element 18 |
| 31 | 28.45 | d31 | air |  |
| 32 | -55.05 | 1.5 | 1.7725 / 49.6 | element 19 |
| 33 | 1340.571 | 3.66 | 1.89286 / 20.4 | element 20 |
| 34 | -108.676 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -6.42961E-06 | -3.43999E-09 | -1.14491E-10 | 1.66468E-12 | -2.03424E-14 |
| 25 | 0 | 2.17161E-05 | -4.0728E-09 | -7.0545E-11 | 1.39799E-12 | -1.84311E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.42 | mm | 0.0497 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.25 deg, position 1 | 18.8 | mm | 0.376 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.64 | mm | 0.179 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.28 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 270 | mm | 1.08 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.4 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.58 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.7024), `ih_2` (calculated 22.7638), `ih_3` (calculated
  22.6053): the printed height is that without distortion.
