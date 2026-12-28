# Zoom lens, 20 elements, 14 to 70 mm, f/4

- lens: US11768348B2/example-16
- source: US11768348B2
- example: Numerical Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 70
- f_number: 4
- half_field_deg: 48 to 12.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
20 elements and 2 aspheric surfaces. The focal length is 14 to 70 mm at f/4, with a half field of 48
to 12.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d20 | d23 | d27 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 4 | 48 | 0.86 | 43.02 | 19.47 | 1.68 | 22.64 | 0.2 |
| 2 | 29.99 | 4 | 27.41 | 22.76 | 21.11 | 8.41 | 12.73 | 12.92 | 9.92 |
| 3 | 70 | 4 | 12.52 | 41.91 | 1.96 | 0.91 | 20.24 | 1.68 | 21.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.79514 | 2.35 | 1.75 / 38.7 | element 1, asphere |
| 2 | 30.85658 | 16.40738 | air |  |
| 3 | 196.60637 | 1.9 | 1.651597 / 58.55 | element 2 |
| 4 | 44.99592 | 7.68165 | air |  |
| 5 | 498.04019 | 1.9 | 1.651597 / 58.55 | element 3 |
| 6 | 84.92209 | 2.82816 | air |  |
| 7 | 56.13763 | 4.39801 | 1.92286 / 18.9 | element 4 |
| 8 | 126.13711 | 3.75466 | air |  |
| 9 | 16859.9206 | 4.62359 | 1.603112 / 60.64 | element 5 |
| 10 | -103.28713 | 11.98451 | air |  |
| 11 | 131.16506 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 37.06702 | 6.76677 | 1.496999 / 81.54 | element 7 |
| 13 | -287.61984 | 0.2 | air |  |
| 14 | 68.00038 | 6.14764 | 1.729157 / 54.68 | element 8 |
| 15 | -89.278 | d15 | air |  |
| 16 | -117.13481 | 1 | 1.834807 / 42.73 | element 9 |
| 17 | 31.16589 | 3.75661 | air |  |
| 18 | -53.87755 | 1 | 1.43875 / 94.93 | element 10 |
| 19 | 30.33852 | 2.84665 | 1.85478 / 24.8 | element 11 |
| 20 | 90.35387 | d20 | air |  |
| 21 | infinity | 1.27237 | air | stop |
| 22 | 40.99171 | 3.73439 | 1.583126 / 59.38 | element 12 |
| 23 | -1409.31036 | d23 | air | asphere |
| 24 | 37.59129 | 1.15 | 2.001 / 29.13 | element 13 |
| 25 | 22.79043 | 0.2 | air |  |
| 26 | 22.54349 | 5.9439 | 1.48749 / 70.23 | element 14 |
| 27 | -66.37511 | d27 | air |  |
| 28 | -753.03792 | 1.15 | 1.95375 / 32.32 | element 15 |
| 29 | 33.38156 | 2.8412 | 1.95906 / 17.47 | element 16 |
| 30 | 72.84342 | d30 | air |  |
| 31 | -1225.06503 | 4.3028 | 1.496999 / 81.54 | element 17 |
| 32 | -41.3342 | d32 | air |  |
| 33 | 70.54836 | 4.5191 | 1.496999 / 81.54 | element 18 |
| 34 | -157.46993 | 1 | air |  |
| 35 | -355.37534 | 4.89312 | 1.496999 / 81.54 | element 19 |
| 36 | -37.46084 | 1.3 | 2.001 / 29.13 | element 20 |
| 37 | -125.74633 | 46.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.8117 | 1.59561E-06 | -2.1492E-10 | 1.13491E-13 |
| 23 | 0 | 4.02936E-06 | -1.28229E-09 | 6.75741E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.01 | mm | 0.184 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.0 deg, position 1 | 15.55 | mm | 0.311 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.01 | mm | 0.184 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.41 deg, position 2 | 15.55 | mm | 0.311 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.01 | mm | 0.184 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.52 deg, position 3 | 15.55 | mm | 0.311 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- The conic constant of surface 23 is printed garbled ('∞e+000') and is read as 0.
- **Doubtful value** `ih_1` (calculated 14.6928): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 16.3012): printed 15.55; the chief ray at 27.41° lands at
  16.30 (distortion).
- **Doubtful value** `ih_3` (calculated 16.108): printed 15.55; the chief ray at 12.52° lands at
  16.11 (distortion).
