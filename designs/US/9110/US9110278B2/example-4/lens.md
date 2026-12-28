# Zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1

- lens: US9110278B2/example-4
- source: US9110278B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 23.3
- f_number: 4.1
- half_field_deg: 62.42 to 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.3 to 23.3 mm at
f/4.1, with a half field of 62.42 to 42.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 | d31 |
|---|---|---|---|---|---|---|
| 1 | 11.3 | 4.1 | 62.42 | 36.47 | 4.48 | 38.79478 |
| 2 | 17.33 | 4.1 | 51.3 | 13.23 | 5.14 | 50.976645 |
| 3 | 23.3 | 4.1 | 42.88 | 2 | 5.79 | 63.159566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.312 | 3.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 31.8 | 9.06 | air |  |
| 3 | 40.893 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 28.341 | 6.81 | air | asphere |
| 5 | 44.162 | 2.8 | 1.854 / 40.4 | element 3, asphere |
| 6 | 22.356 | 11.81 | air |  |
| 7 | -151.83 | 2 | 1.59522 / 67.7 | element 4 |
| 8 | 32.259 | 5.59 | air |  |
| 9 | -269.657 | 1.7 | 1.59522 / 67.7 | element 5 |
| 10 | 56.161 | 2.13 | air |  |
| 11 | 47.567 | 6.23 | 1.834 / 37.2 | element 6 |
| 12 | -103.398 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 22.995 | 1 | 1.91082 / 35.3 | element 7 |
| 15 | 13.351 | 6.2 | 1.6398 / 34.5 | element 8 |
| 16 | 180.927 | d16 | air |  |
| 17 | 67.633 | 4.22 | 1.54814 / 45.8 | element 9 |
| 18 | -25.185 | 0.17 | air |  |
| 19 | -28.675 | 0.8 | 1.91082 / 35.3 | element 10 |
| 20 | 60.274 | 0.15 | air |  |
| 21 | 25.254 | 3.24 | 1.59551 / 39.2 | element 11 |
| 22 | 167.8 | 1.53 | air |  |
| 23 | infinity | 0.02 | air |  |
| 24 | 40.878 | 0.9 | 1.83481 / 42.7 | element 12 |
| 25 | 12.912 | 4.54 | 1.497 / 81.5 | element 13 |
| 26 | 63.16 | 0.15 | air |  |
| 27 | 20.391 | 6.57 | 1.497 / 81.5 | element 14 |
| 28 | -21.473 | 0.15 | air |  |
| 29 | -42.995 | 0.9 | 1.7725 / 49.6 | element 15 |
| 30 | 14.919 | 4.87 | 1.58313 / 59.4 | element 16 |
| 31 | -90.284 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.94782E-06 | -6.13658E-09 | 5.11232E-12 | -2.37027E-15 | 5.04845E-19 | 0 |
| 4 | -0.365317 | 9.64145E-06 | -2.32268E-08 | 4.17146E-11 | -9.6637E-14 | 6.07626E-17 | 0 |
| 5 | 1.03867 | -2.01437E-06 | -1.10269E-08 | 2.20578E-11 | -4.71505E-14 | 3.34355E-17 | -6.70766E-21 |
| 31 | -36.3296 | 2.09015E-05 | 3.75425E-08 | 2.56281E-10 | -2.15932E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.42 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.33 | mm | 0.0693 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.96 | mm | 0.204 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.3 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.13 | mm | 0.253 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.88 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
