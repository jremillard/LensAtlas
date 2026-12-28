# Zoom lens, 19 elements, 24.72 to 131 mm, f/4.08 to 4.12

- lens: US12663625B2/example-4
- source: US12663625B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 131
- f_number: 4.08 to 4.12
- half_field_deg: 38.54 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 24.72 to 131 mm at f/4.08 to 4.12, with a
half field of 38.54 to 9.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.08 | 38.54 | 0.8 | 23.11 | 6.67 | 2.21 | 16.63 | 13.4 |
| 2 | 69.21 | 4.08 | 17.36 | 29.34 | 6.82 | 2.47 | 3.4 | 15.44 | 32.85 |
| 3 | 131 | 4.12 | 9.38 | 48.34 | 2.39 | 0.99 | 1.33 | 17.51 | 47.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.633 | 2.1 | 1.85478 / 24.8 | element 1 |
| 2 | 74.843 | 6.06 | 1.59522 / 67.7 | element 2 |
| 3 | 341.871 | 0.15 | air |  |
| 4 | 71.109 | 5.75 | 1.59522 / 67.7 | element 3 |
| 5 | 363.658 | d5 | air |  |
| 6 | 167.733 | 1.3 | 1.883 / 40.8 | element 4 |
| 7 | 20.705 | 5.15 | air |  |
| 8 | 1990.121 | 1.1 | 1.59522 / 67.7 | element 5 |
| 9 | 21.243 | 4.62 | 1.85478 / 24.8 | element 6 |
| 10 | 114.728 | 1.63 | air |  |
| 11 | -67.322 | 3.73 | 1.65412 / 39.7 | element 7 |
| 12 | -21.185 | 1.05 | 1.76385 / 48.5 | element 8 |
| 13 | -411.223 | d13 | air | asphere |
| 14 | infinity | 0.4 | air | stop |
| 15 | 37.481 | 2.89 | 2.001 / 29.1 | element 9 |
| 16 | 250.547 | 0.8 | air |  |
| 17 | 32.984 | 1.1 | 1.883 / 40.8 | element 10 |
| 18 | 20.601 | 5.92 | 1.48749 / 70.2 | element 11 |
| 19 | -79.896 | 3.1 | air |  |
| 20 | -24.603 | 1.05 | 1.7888 / 28.4 | element 12, asphere |
| 21 | 46.293 | 2.86 | 1.497 / 81.5 | element 13 |
| 22 | -206.809 | d22 | air |  |
| 23 | 30.041 | 6.55 | 1.59522 / 67.7 | element 14 |
| 24 | -50.542 | 0.35 | air |  |
| 25 | 34.114 | 5.69 | 1.59522 / 67.7 | element 15 |
| 26 | -70.22 | 0.15 | air |  |
| 27 | -3487.44 | 1.7 | 1.854 / 40.4 | element 16, asphere |
| 28 | 104.295 | d28 | air | asphere |
| 29 | 108.171 | 0.9 | 1.804 / 46.5 | element 17 |
| 30 | 26.004 | d30 | air |  |
| 31 | -116.406 | 1.4 | 1.6134 / 44.3 | element 18 |
| 32 | 37.527 | 5.58 | 1.84666 / 23.8 | element 19 |
| 33 | 1518.207 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -2.19979E-06 | -3.92638E-09 | 2.16253E-11 | 1.20024E-13 | -1.24115E-15 |
| 20 | 0 | 1.02026E-05 | 1.45605E-08 | -4.60953E-11 | 3.55563E-13 | -1.81015E-15 |
| 27 | 0 | -3.27702E-05 | -2.50635E-08 | 7.81546E-10 | -4.86515E-12 | 1.11082E-14 |
| 28 | 0 | -3.94923E-06 | -7.45729E-09 | 8.07531E-10 | -5.29537E-12 | 1.24312E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.4 | mm | 0.0536 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.54 deg, position 1 | 19.69 | mm | 0.394 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 69.21 | mm | 0.277 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.85 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.36 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.26 | mm | 0.189 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.38 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 18.1281), `ih_2` (calculated 22.7433), `ih_3` (calculated
  22.6144): the printed height is that without distortion.
