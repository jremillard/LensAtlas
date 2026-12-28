# Zoom lens, 16 elements, 12.36 to 23.28 mm, f/4.12

- lens: US9684155B2/example-2
- source: US9684155B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 23.28
- f_number: 4.12
- half_field_deg: 60.26 to 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 16 elements and 4 aspheric surfaces. The focal length is 12.36 to 23.28
mm at f/4.12, with a half field of 60.26 to 42.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d13 | d31 |
|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.12 | 60.26 | 20.62 | 9.4 | 40.01 |
| 2 | 17.82 | 4.12 | 50.52 | 6.58 | 6.6 | 51.17 |
| 3 | 23.28 | 4.12 | 42.9 | 0.44 | 3.8 | 62.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.54 | 2.6 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 25.367 | 8.07 | air |  |
| 3 | 28.749 | 2.6 | 1.58383 / 59.4 | element 2 |
| 4 | 16.316 | 10.33 | air | asphere |
| 5 | 100.001 | 2.1 | 1.854 / 40.4 | element 3 |
| 6 | 32.421 | 6.16 | air | asphere |
| 7 | 189.979 | 1.3 | 1.59522 / 67.7 | element 4 |
| 8 | 39.134 | 5.01 | air |  |
| 9 | -53.88 | 1.2 | 1.43875 / 94.9 | element 5 |
| 10 | 56.561 | 0.15 | air |  |
| 11 | 36.018 | 7.45 | 1.72047 / 34.7 | element 6 |
| 12 | -99.582 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1.74 | air | stop |
| 15 | 20.662 | 1 | 2.001 / 29.1 | element 7 |
| 16 | 15.022 | 7.9 | 1.6134 / 44.3 | element 8 |
| 17 | -32.08 | 1.45 | air |  |
| 18 | -26.143 | 0.9 | 1.91082 / 35.3 | element 9 |
| 19 | 26.601 | 3.61 | 1.85478 / 24.8 | element 10 |
| 20 | -105.795 | 3.69 | air |  |
| 21 | infinity | 0 | air |  |
| 22 | 29.922 | 0.95 | 1.883 / 40.8 | element 11 |
| 23 | 14.726 | 6 | 1.497 / 81.5 | element 12 |
| 24 | -106.579 | 0.14 | air |  |
| 25 | -86.482 | 0.95 | 1.76421 / 50.4 | element 13 |
| 26 | 81.303 | 0.15 | air |  |
| 27 | 21.584 | 6.24 | 1.497 / 81.5 | element 14 |
| 28 | -28.319 | 0.2 | air |  |
| 29 | -261.504 | 1.05 | 1.883 / 40.8 | element 15 |
| 30 | 19.182 | 5.48 | 1.58313 / 59.4 | element 16 |
| 31 | -103.197 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.42646E-06 | -8.86916E-09 | 1.26766E-11 | -9.48216E-15 | 3.74162E-18 | -2.77582E-22 |
| 4 | -1.00193 | 9.47246E-06 | -3.04033E-08 | -9.25956E-11 | 1.29892E-13 | 0 | 0 |
| 6 | 0 | 2.20599E-05 | 2.45095E-08 | 5.49604E-10 | -3.00594E-12 | 8.33695E-15 | 0 |
| 31 | 0 | 2.69196E-05 | 2.94334E-08 | 8.62945E-10 | -6.99775E-12 | 3.65541E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.01 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.26 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.17 | mm | 0.205 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.52 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.34 | mm | 0.249 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.9 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
