# Zoom lens, 19 elements, 18.52 to 130.96 mm, f/3.65 to 5.88

- lens: US10416421B2/data-6
- source: US10416421B2
- example: Numerical Data 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.52 to 130.96
- f_number: 3.65 to 5.88
- half_field_deg: 36.41 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and 4 aspheric surfaces. The focal length is 18.52 to 130.96
mm at f/3.65 to 5.88, with a half field of 36.41 to 5.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d27 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.52 | 3.65 | 36.41 | 0.88 | 17.43 | 4.6 | 1.65 | 12.62 |
| 2 | 48.85 | 4.92 | 15.62 | 16.03 | 5.94 | 2.88 | 3.36 | 27.62 |
| 3 | 130.96 | 5.88 | 5.95 | 32.92 | 1 | 5.05 | 1.2 | 40.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.919 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 39.536 | 6.19 | 1.497 / 81.5 | element 2 |
| 3 | -4371.474 | 0.15 | air |  |
| 4 | 40.946 | 5.23 | 1.6968 / 55.5 | element 3 |
| 5 | 415.882 | d5 | air |  |
| 6 | 97.524 | 1.4 | 1.8322 / 40.1 | element 4, asphere |
| 7 | 11.67 | 4.88 | air |  |
| 8 | -20.888 | 1 | 1.8515 / 40.8 | element 5 |
| 9 | 51.468 | 0.15 | air |  |
| 10 | 30.48 | 4.07 | 1.89286 / 20.4 | element 6 |
| 11 | -27.298 | 1.75 | air |  |
| 12 | -14.088 | 0.9 | 2.001 / 29.1 | element 7 |
| 13 | -22.558 | d13 | air |  |
| 14 | infinity | 1.45 | air | stop |
| 15 | 24.541 | 2.34 | 1.7859 / 44.2 | element 8 |
| 16 | -462.815 | 0.15 | air |  |
| 17 | 21.055 | 3.27 | 1.56732 / 42.8 | element 9 |
| 18 | -29.997 | 1.69 | 1.83481 / 42.7 | element 10 |
| 19 | 27.468 | 1.2 | air |  |
| 20 | 19.11 | 1 | 1.762 / 40.1 | element 11 |
| 21 | 10.039 | 4.17 | 1.58313 / 59.4 | element 12 |
| 22 | -57.56 | 1.2 | air | asphere |
| 23 | -69.447 | 1 | 1.6727 / 32.1 | element 13 |
| 24 | 12.421 | 3.05 | 1.51633 / 64.1 | element 14 |
| 25 | -45.048 | d25 | air |  |
| 26 | 16.484 | 3.18 | 1.4971 / 81.6 | element 15, asphere |
| 27 | -89.85 | d27 | air | asphere |
| 28 | 85.274 | 0.7 | 1.734 / 51.5 | element 16 |
| 29 | 14.726 | 2.75 | air |  |
| 30 | -27.473 | 6.1 | 1.5927 / 35.3 | element 17 |
| 31 | -10.788 | 0.8 | 1.7725 / 49.6 | element 18 |
| 32 | -54.923 | 1.15 | air |  |
| 33 | 35.645 | 3.98 | 1.5927 / 35.3 | element 19 |
| 34 | -178.719 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5195E-05 | -7.93371E-09 | -2.15457E-11 | 1.53632E-12 |
| 22 | 0 | 1.73868E-05 | -1.121E-07 | -1.45283E-09 | 1.132796E-11 |
| 26 | 0 | -2.4322E-05 | 1.79012E-08 | -9.65365E-09 | -3.75584E-11 |
| 27 | 0 | 2.11717E-05 | -1.85645E-08 | -1.07067E-08 | -2.36482E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.52 | mm | 0.0741 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.41 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 48.85 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.62 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.62 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 130.96 | mm | 0.524 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.18 | mm | 0.161 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.95 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful values** `ih_1` (calculated 12.9418), `ih_2` (calculated 14.0182), `ih_3` (calculated
  14.0061): the printed height is that without distortion.
