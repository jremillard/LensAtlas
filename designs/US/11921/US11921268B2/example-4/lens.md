# Zoom lens, 21 elements, 20.7 to 48.99 mm, f/2.22

- lens: US11921268B2/example-4
- source: US11921268B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.7 to 48.99
- f_number: 2.22
- half_field_deg: 46.27 to 23.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 3 aspheric surfaces. The focal length is 20.7 to 48.99 mm at f/2.22, with a half
field of 46.27 to 23.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 20.7 | 2.22 | 46.27 | 1 | 2.58 | 25.32 | 22.28 |
| 2 | 29.75 | 2.22 | 36.03 | 22.45 | 7.88 | 9.68 | 11.17 |
| 3 | 48.99 | 2.22 | 23.83 | 43.9 | 1.84 | 2.79 | 2.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.054 | 2.8 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 37.584 | 11.33 | air |  |
| 3 | 76.25 | 2 | 1.83481 / 42.7 | element 2 |
| 4 | 45.503 | 19.88 | air |  |
| 5 | -59.602 | 1.7 | 1.57099 / 50.8 | element 3 |
| 6 | 283.787 | 0.84 | air |  |
| 7 | 153.439 | 9.17 | 1.85478 / 24.8 | element 4 |
| 8 | -159.484 | 2.5 | air |  |
| 9 | 101.767 | 12.17 | 1.53775 / 74.7 | element 5, asphere |
| 10 | -121.927 | 4.65 | air |  |
| 11 | 120.009 | 2 | 1.85478 / 24.8 | element 6 |
| 12 | 54.443 | 14.97 | 1.43875 / 94.7 | element 7 |
| 13 | -380.52 | 0.4 | air |  |
| 14 | 127.432 | 14.42 | 1.497 / 81.5 | element 8 |
| 15 | -74.384 | d15 | air |  |
| 16 | 71.787 | 1.2 | 1.6968 / 55.5 | element 9 |
| 17 | 26.336 | 7.1 | air |  |
| 18 | -188.242 | 1 | 1.43875 / 94.7 | element 10 |
| 19 | 52.154 | 0.2 | air |  |
| 20 | 37.475 | 3.86 | 1.7847 / 26.3 | element 11 |
| 21 | 109.771 | 5.05 | air |  |
| 22 | -43.462 | 1.1 | 1.755 / 52.3 | element 12 |
| 23 | -1234.483 | d23 | air |  |
| 24 | 367.271 | 3.4 | 1.51823 / 58.9 | element 13 |
| 25 | -230.193 | d25 | air |  |
| 26 | 79.489 | 4.76 | 1.58313 / 59.4 | element 14, asphere |
| 27 | -136.12 | 0.3 | air |  |
| 28 | infinity | d28 | air | stop |
| 29 | 41.345 | 6.74 | 1.497 / 81.5 | element 15 |
| 30 | -214.061 | 0.2 | air |  |
| 31 | 69.823 | 1.1 | 2.001 / 29.1 | element 16 |
| 32 | 26.443 | 9.15 | 1.51823 / 58.9 | element 17 |
| 33 | -469.207 | 16.84 | air |  |
| 34 | 44.436 | 7.69 | 1.92286 / 18.9 | element 18 |
| 35 | -48.833 | 1.1 | 1.85478 / 24.8 | element 19 |
| 36 | 31.278 | 7.04 | air |  |
| 37 | 48.108 | 10.04 | 1.43875 / 94.7 | element 20 |
| 38 | -28.973 | 1.1 | 2.00272 / 19.3 | element 21 |
| 39 | -109.501 | 25.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.12899E-06 | -1.0131E-09 | 5.13195E-13 | -1.62296E-16 | 2.26583E-20 |
| 9 | 0 | -1.53479E-06 | 2.96887E-10 | -1.30537E-13 | 3.73425E-17 | 0 |
| 26 | 0 | -1.81563E-06 | 9.59566E-11 | -4.43813E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.7 | mm | 0.0828 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.05 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.27 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 29.75 | mm | 0.119 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.05 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.03 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.99 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.05 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.83 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- Surface 9 A8 is misprinted as '-l.30537e-013' and read as -1.30537e-13.
- **Doubtful value** `ih_1` (calculated 20.5892): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 22.1191): printed image height 21.64 mm is the same at all
  zoom positions; the real chief ray at the printed half field gives 22.12 mm (distortion).
- **Doubtful value** `ih_3` (calculated 22.6086): printed image height 21.64 mm is the same at all
  zoom positions; the real chief ray at the printed half field gives 22.61 mm (distortion).
