# Zoom lens, 18 elements, 29.5 to 62.01 mm, f/2.05

- lens: US11513313B2/example-4
- source: US11513313B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.5 to 62.01
- f_number: 2.05
- half_field_deg: 36.26 to 19.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and camera system". It has 18
elements and 5 aspheric surfaces. The focal length is 29.5 to 62.01 mm at f/2.05, with a half field
of 36.26 to 19.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d32 |
|---|---|---|---|---|---|---|
| 1 | 29.5 | 2.05 | 36.26 | 3.3 | 19.97 | 27.86 |
| 2 | 55.96 | 2.05 | 21.14 | 15.88 | 3.33 | 44.59 |
| 3 | 62.01 | 2.05 | 19.23 | 19.84 | 2.06 | 45.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.854 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 67.631 | 9.2 | 1.72916 / 54.7 | element 2 |
| 3 | 234.942 | 0.15 | air |  |
| 4 | 55.67 | 8.42 | 1.7725 / 49.6 | element 3 |
| 5 | 166.444 | d5 | air |  |
| 6 | 141.978 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 21.106 | 9.92 | air |  |
| 8 | -47.855 | 0.9 | 1.76385 / 48.5 | element 5 |
| 9 | 26.216 | 8.34 | 1.85478 / 24.8 | element 6 |
| 10 | -52.51 | 2.34 | air |  |
| 11 | -31.512 | 5.59 | 1.51742 / 52.4 | element 7 |
| 12 | -18.748 | 1.2 | 1.883 / 40.8 | element 8 |
| 13 | -42.199 | d13 | air | asphere |
| 14 | infinity | 0.3 | air | stop |
| 15 | 57.61 | 4.12 | 1.72916 / 54.7 | element 9 |
| 16 | 181.689 | 0.15 | air |  |
| 17 | 39.841 | 9.76 | 1.804 / 46.6 | element 10 |
| 18 | -112.072 | 3.63 | air | asphere |
| 19 | -76.051 | 1.5 | 1.738 / 32.3 | element 11 |
| 20 | 22.014 | 8.48 | 1.497 / 81.5 | element 12 |
| 21 | 77.733 | 9.98 | air |  |
| 22 | 41.069 | 7.32 | 1.43875 / 94.7 | element 13 |
| 23 | -155.403 | 0.15 | air |  |
| 24 | 32.33 | 7.09 | 1.59522 / 67.7 | element 14 |
| 25 | -190.252 | 0.3 | air |  |
| 26 | 78.705 | 1.1 | 1.69895 / 30.1 | element 15 |
| 27 | 29.27 | 6.2 | air |  |
| 28 | infinity | 2 | 1.854 / 40.4 | element 16, asphere |
| 29 | 72.196 | 0.5 | air | asphere |
| 30 | 49.371 | 1.2 | 1.48749 / 70.2 | element 17 |
| 31 | 34.914 | 5.66 | 1.85025 / 30.1 | element 18 |
| 32 | 105.61 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.40847E-06 | -6.65502E-09 | 2.33218E-11 | -4.27753E-14 | 3.97452E-17 |
| 13 | 0 | -1.8955E-06 | -1.66337E-09 | -5.39284E-12 | 9.54074E-15 | 2.00846E-18 |
| 18 | 0 | 3.02728E-06 | -3.04809E-09 | 1.61555E-12 | -6.28747E-15 | 8.01506E-18 |
| 28 | 0 | -5.48184E-05 | 1.47546E-07 | -1.54308E-10 | 5.34243E-15 | 3.31189E-17 |
| 29 | 0 | -4.52422E-05 | 1.72898E-07 | -2.36785E-10 | 1.82207E-13 | -7.90015E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.5 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.86 | mm | 0.111 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.26 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 55.96 | mm | 0.224 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.59 | mm | 0.178 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.14 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 62.01 | mm | 0.248 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.27 | mm | 0.181 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.23 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 20.2708): the printed height is that without distortion.
