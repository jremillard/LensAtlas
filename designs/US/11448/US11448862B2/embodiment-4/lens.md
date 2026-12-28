# Zoom lens, 17 elements, 56.9 to 241.3 mm, f/4.68 to 6.55

- lens: US11448862B2/embodiment-4
- source: US11448862B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.9 to 241.3
- f_number: 4.68 to 6.55
- half_field_deg: 13.5 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and one aspheric surface. The focal length is 56.9 to 241.3 mm at f/4.68
to 6.55, with a half field of 13.5 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d24 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.9 | 4.68 | 13.5 | 1.39 | 11.64 | 8 | 12.84 | 13.5 | 13.47 |
| 2 | 130 | 5.88 | 6 | 39.62 | 8.48 | 4.17 | 17.94 | 7.68 | 21.19 |
| 3 | 241.3 | 6.55 | 3.24 | 52.46 | 1.51 | 1 | 16.63 | 1 | 39.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.864 | 4.08 | 1.497 / 81.5 | element 1 |
| 2 | 307.519 | 0.15 | air |  |
| 3 | 53.5 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 31.167 | 5.25 | 1.497 / 81.5 | element 3 |
| 5 | 180.861 | d5 | air |  |
| 6 | -246.352 | 0.8 | 1.76385 / 48.5 | element 4 |
| 7 | 12.863 | 2.58 | 1.85478 / 24.8 | element 5 |
| 8 | 53.53 | 0.61 | air |  |
| 9 | -132.104 | 0.7 | 1.76385 / 48.5 | element 6 |
| 10 | 44.839 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 61.385 | 1.71 | 1.7725 / 49.6 | element 7 |
| 13 | -71.862 | 0.15 | air |  |
| 14 | 28.076 | 2.36 | 1.497 / 81.5 | element 8 |
| 15 | -42.418 | 0.8 | 2.0509 / 26.9 | element 9 |
| 16 | 121.058 | 7.3 | air |  |
| 17 | 240.613 | 0.7 | 2.0509 / 26.9 | element 10 |
| 18 | 21.375 | 2.5 | 1.51742 / 52.4 | element 11 |
| 19 | -45.645 | 0.1 | air |  |
| 20 | 25.049 | 2.05 | 1.834 / 37.2 | element 12 |
| 21 | -151.724 | d21 | air |  |
| 22 | 129.389 | 1.21 | 1.85896 / 22.7 | element 13 |
| 23 | -73.555 | 0.7 | 1.72916 / 54.7 | element 14 |
| 24 | 15.751 | d24 | air |  |
| 25 | 232.809 | 2.91 | 1.6968 / 55.5 | element 15 |
| 26 | -26.286 | d26 | air |  |
| 27 | -34.927 | 1.29 | 1.5311 / 55.9 | element 16, asphere |
| 28 | -34.25 | 0.62 | air |  |
| 29 | -23.969 | 1 | 1.61997 / 63.9 | element 17 |
| 30 | 90.458 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | 1.35565E-05 | 5.97629E-08 | -1.22936E-09 | 1.834E-11 | -8.70844E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.9 | mm | 0.228 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.5 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.0 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 241.3 | mm | 0.965 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
