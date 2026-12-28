# Zoom lens, 11 elements, 15.45 to 43.66 mm, f/3.55 to 6.44

- lens: US10175464B2/embodiment-1
- source: US10175464B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.66
- f_number: 3.55 to 6.44
- half_field_deg: 41.48 to 17.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 5 aspheric surfaces. The focal length is 15.45 to 43.66
mm at f/3.55 to 6.44, with a half field of 41.48 to 17.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.55 | 41.48 | 24.71 | 1 | 6.45 | 1.73 |
| 2 | 27.69 | 4.74 | 26.26 | 8.18 | 2.45 | 4.99 | 10.94 |
| 3 | 43.66 | 6.44 | 17.37 | 1.12 | 3.36 | 4.09 | 23.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.24 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 13.575 | 5.43 | air |  |
| 3 | 90.868 | 2.11 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 28.303 | 0.2 | air | asphere |
| 5 | 25.31 | 3.76 | 1.84666 / 23.9 | element 3 |
| 6 | 56.582 | d6 | air |  |
| 7 | 806.621 | 1.76 | 1.48749 / 70.2 | element 4 |
| 8 | -29.802 | 0.8 | air |  |
| 9 | 10.514 | 3.32 | 1.60311 / 60.6 | element 5 |
| 10 | -147.363 | 0.5 | 1.90366 / 31.3 | element 6 |
| 11 | 23.292 | 2.69 | air |  |
| 12 | infinity | 2.02 | air | stop |
| 13 | 14.472 | 1.88 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 354.388 | d14 | air |  |
| 15 | 41.527 | 0.62 | 1.7 / 48.1 | element 8 |
| 16 | 8.797 | 1.29 | 1.53775 / 74.7 | element 9 |
| 17 | 13.459 | d17 | air |  |
| 18 | -11.998 | 1.86 | 1.52996 / 55.8 | element 10, asphere |
| 19 | -16.16 | d19 | air | asphere |
| 20 | -58.903 | 3.84 | 1.58913 / 61.1 | element 11 |
| 21 | -22.779 | 11.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.78582E-05 | 5.37905E-07 | -5.04609E-09 | 2.55009E-11 | -5.86232E-14 |
| 4 | 0 | -6.0992E-05 | 4.97325E-07 | -6.17039E-09 | 3.51824E-11 | -1.05215E-13 |
| 13 | 0 | -1.05211E-04 | -7.51239E-07 | -1.59107E-08 | 0 | 0 |
| 18 | 0 | -4.49801E-04 | 9.96347E-06 | -3.67378E-07 | 4.59367E-09 | 3.77288E-11 |
| 19 | 0 | -2.25814E-04 | 5.01006E-06 | -9.37488E-08 | 1.0077E-09 | 4.04325E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.05 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.69 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.05 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.66 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.05 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
