# Zoom lens, 19 elements, 25.95 to 200 mm, f/4.5 to 7.1

- lens: US11768361B2/example-5
- source: US11768361B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.95 to 200
- f_number: 4.5 to 7.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 19 elements and 2 aspheric surfaces. The focal length is 25.95 to 200 mm at f/4.5 to 7.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d24 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.95 | 4.5 | not given | 1.33 | 23.91 | 2.66 | 12.15 | 6.52 | 31.56 |
| 2 | 83.22 | 5.8 | not given | 33.26 | 7.79 | 2.98 | 5.31 | 8.67 | 58.54 |
| 3 | 200 | 7.1 | not given | 58.29 | 2.35 | 3.66 | 2.57 | 5.19 | 75.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.814 | 1.85 | 1.85025 / 30.1 | element 1 |
| 2 | 69.416 | 7.99 | 1.497 / 81.5 | element 2 |
| 3 | -2086.59 | 0.15 | air |  |
| 4 | 68.855 | 6.3 | 1.603 / 65.4 | element 3 |
| 5 | 516.189 | d5 | air |  |
| 6 | 159.304 | 1.28 | 1.8515 / 40.8 | element 4 |
| 7 | 21.523 | 4.83 | air |  |
| 8 | -54.834 | 1.09 | 1.834 / 37.2 | element 5 |
| 9 | 51.882 | 1.38 | air |  |
| 10 | 46.488 | 3.9 | 1.92286 / 18.9 | element 6 |
| 11 | -63.719 | 1.01 | air |  |
| 12 | -32.6 | 1.03 | 1.755 / 52.3 | element 7 |
| 13 | 2153.054 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 29.82 | 4.02 | 1.762 / 40.1 | element 8 |
| 16 | 452.957 | 0.15 | air |  |
| 17 | 22.394 | 3.98 | 1.58267 / 46.4 | element 9 |
| 18 | 110.222 | 0.82 | 1.95375 / 32.3 | element 10 |
| 19 | 22.609 | 2.05 | air |  |
| 20 | 32.771 | 0.8 | 2.001 / 29.1 | element 11 |
| 21 | 17.525 | 3.72 | 1.72 / 42 | element 12 |
| 22 | -66.125 | d22 | air |  |
| 23 | -29.267 | 0.8 | 2.001 / 29.1 | element 13 |
| 24 | -107.672 | d24 | air |  |
| 25 | 51.345 | 2.15 | 1.56883 / 56.4 | element 14, asphere |
| 26 | 94.496 | 1.57 | air | asphere |
| 27 | -118.928 | 1.25 | 1.90366 / 31.3 | element 15 |
| 28 | 112.336 | 6.26 | 1.59522 / 67.7 | element 16 |
| 29 | -29.733 | 0.15 | air |  |
| 30 | 43.123 | 5.33 | 1.497 / 81.5 | element 17 |
| 31 | -59.141 | d31 | air |  |
| 32 | 472.486 | 3.56 | 1.7552 / 27.5 | element 18 |
| 33 | -44.196 | 1.1 | 1.713 / 53.9 | element 19 |
| 34 | 30.61 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | -1 | -1.4412E-05 | -1.72139E-07 | 6.29388E-10 | -6.67987E-12 | 2.15798E-14 |
| 26 | -1 | 5.28509E-06 | -1.70632E-07 | 4.72211E-10 | -4.49686E-12 | 1.50425E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.95 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.56 | mm | 0.126 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 83.22 | mm | 0.333 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.54 | mm | 0.234 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.59 | mm | 0.302 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
