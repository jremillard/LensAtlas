# Zoom lens, 15 elements, 11.6 to 23.3 mm, f/4.1

- lens: US9110278B2/example-6
- source: US9110278B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.6 to 23.3
- f_number: 4.1
- half_field_deg: 61.8 to 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 15 elements and 4 aspheric surfaces. The focal length is 11.6 to 23.3 mm at
f/4.1, with a half field of 61.8 to 42.88 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d29 |
|---|---|---|---|---|---|---|
| 1 | 11.6 | 4.1 | 61.8 | 36.86 | 4.61 | 38.821285 |
| 2 | 18 | 4.1 | 50.24 | 12.29 | 5.92 | 51.665138 |
| 3 | 23.3 | 4.1 | 42.88 | 2 | 6.48 | 62.539898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.441 | 3.5 | 1.72 / 50.2 | element 1, asphere |
| 2 | 34.503 | 25 | air | asphere |
| 3 | 221.461 | 2.8 | 1.854 / 40.4 | element 2 |
| 4 | 26.189 | 6.37 | air | asphere |
| 5 | 133.252 | 2 | 1.59522 / 67.7 | element 3 |
| 6 | 27.948 | 6.65 | air |  |
| 7 | -75.735 | 1.7 | 1.59522 / 67.7 | element 4 |
| 8 | 46.632 | 2.18 | air |  |
| 9 | 47.302 | 6.77 | 1.883 / 40.8 | element 5 |
| 10 | -74.588 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 24.601 | 1 | 1.91082 / 35.3 | element 6 |
| 13 | 13.97 | 5.76 | 1.64769 / 33.8 | element 7 |
| 14 | 229.511 | d14 | air |  |
| 15 | 42.848 | 4.93 | 1.51742 / 52.4 | element 8 |
| 16 | -26.067 | 0.28 | air |  |
| 17 | -29.518 | 0.9 | 1.883 / 40.8 | element 9 |
| 18 | 75.113 | 0.15 | air |  |
| 19 | 31.599 | 3.49 | 1.51823 / 58.9 | element 10 |
| 20 | -601.994 | 1.5 | air |  |
| 21 | infinity | 0 | air |  |
| 22 | 68.287 | 0.9 | 1.83481 / 42.7 | element 11 |
| 23 | 13.73 | 4.52 | 1.497 / 81.5 | element 12 |
| 24 | 67.404 | 0.15 | air |  |
| 25 | 21.859 | 6.35 | 1.497 / 81.5 | element 13 |
| 26 | -22.27 | 0.15 | air |  |
| 27 | -52.813 | 0.9 | 1.7725 / 49.6 | element 14 |
| 28 | 14.484 | 6.32 | 1.58313 / 59.4 | element 15 |
| 29 | -78.136 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.10736E-05 | -1.00765E-08 | 7.30781E-12 | -3.08767E-15 | 6.00371E-19 | 0 |
| 2 | 0 | 8.11195E-06 | 1.14304E-09 | -7.95403E-12 | 1.10372E-14 | -9.76761E-18 | 0 |
| 4 | -1.63178 | 1.57587E-05 | -2.60985E-08 | 2.07183E-10 | -5.91105E-13 | 9.30911E-16 | -7.14368E-20 |
| 29 | 13.5957 | 1.95159E-05 | 2.55356E-08 | -1.78625E-10 | 8.89323E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.82 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.8 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.65 | mm | 0.207 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.24 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.51 | mm | 0.25 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.88 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
