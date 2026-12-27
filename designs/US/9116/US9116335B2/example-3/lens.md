# Zoom lens, 11 elements, 5.17 to 82.14 mm, f/3.2 to 5.83

- lens: US9116335B2/example-3
- source: US9116335B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 82.14
- f_number: 3.2 to 5.83
- half_field_deg: 33.41 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 6 aspheric surfaces. The focal length is 5.17 to 82.14
mm at f/3.2 to 5.83, with a half field of 33.41 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.2 | 33.41 | 0.43 | 21.4 | 6.76 | 6.82 |
| 2 | 27.9 | 4.75 | 7.91 | 19.06 | 3.2 | 5.55 | 16.57 |
| 3 | 82.14 | 5.83 | 2.7 | 29.02 | 0.1 | 23.99 | 6.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.548 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 31.684 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 709.473 | 0.2 | air |  |
| 4 | 27.56 | 2 | 1.6968 / 55.5 | element 3 |
| 5 | 71.116 | d5 | air |  |
| 6 | 116.559 | 0.65 | 1.6968 / 55.5 | element 4 |
| 7 | 6.113 | 3.9 | air |  |
| 8 | 89.535 | 0.5 | 1.48749 / 70.2 | element 5 |
| 9 | 7.264 | 0.2 | air |  |
| 10 | 7.322 | 2 | 1.6355 / 23.9 | element 6, asphere |
| 11 | 16.651 | d11 | air | asphere |
| 12 | 4.297 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 9.871 | 0.58 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 21.242 | 0.7 | 1.60737 / 27 | element 8, asphere |
| 16 | 4.309 | 0.6 | air | asphere |
| 17 | 5.268 | 1.4 | 1.51823 / 58.9 | element 9 |
| 18 | 65.131 | d18 | air |  |
| 19 | 34.862 | 1.85 | 1.7725 / 49.6 | element 10 |
| 20 | 439.314 | 0.5 | 1.80518 / 25.4 | element 11 |
| 21 | -64.421 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.256117 | -2.25456E-04 | 1.0212E-05 | -3.39102E-07 | 1.24412E-08 | -2.48564E-10 |
| 11 | -18.1471 | 3.63649E-05 | -9.77458E-06 | 3.13539E-07 | -6.9928E-09 | -9.45264E-11 |
| 12 | 0.53573 | -1.09921E-03 | -4.57317E-05 | -1.37667E-06 | 2.94977E-07 | 1.41087E-08 |
| 13 | -10.665 | 3.80632E-04 | 2.45994E-04 | 1.72528E-05 | -1.26302E-06 | 1.29932E-07 |
| 15 | 4.49208 | 1.87248E-03 | 2.04984E-04 | -1.59008E-05 | -1.23179E-06 | -7.04818E-08 |
| 16 | 1.35013 | 2.54657E-03 | -1.68711E-04 | -3.20779E-05 | -4.08649E-06 | -3.78599E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 9.12 | mm | 0.0365 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 27.9 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 18.88 | mm | 0.0755 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 82.14 | mm | 0.329 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 8.45 | mm | 0.0411 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 8.60754), `bf_2` (calculated 18.3665), `bf_3` (calculated 7.92699). The patent means
  something else, or the number was misread.
