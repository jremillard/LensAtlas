# Zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.16 to 4.14

- lens: US9110278B2/example-3
- source: US9110278B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 23.3
- f_number: 4.16 to 4.14
- half_field_deg: 62.42 to 42.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.3 to 23.3 mm at
f/4.16 to 4.14, with a half field of 62.42 to 42.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d16 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 11.3 | 4.16 | 62.42 | 36.55 | 4.41 | 0.65 | 38.827226 |
| 2 | 18 | 4.15 | 50.24 | 11.51 | 3.62 | 1.62 | 51.446414 |
| 3 | 23.3 | 4.14 | 42.87 | 2 | 3 | 2.28 | 61.399808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.958 | 3.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 29.515 | 13.26 | air |  |
| 3 | 59.691 | 3.5 | 1.4971 / 81.6 | element 2 |
| 4 | 21.978 | 6.87 | air | asphere |
| 5 | 104.438 | 2.8 | 1.854 / 40.4 | element 3 |
| 6 | 33.401 | 9.18 | air | asphere |
| 7 | -52.053 | 2 | 1.59522 / 67.7 | element 4 |
| 8 | 58.197 | 2.63 | air |  |
| 9 | -633.593 | 1.7 | 1.59522 / 67.7 | element 5 |
| 10 | 64.481 | 0.15 | air |  |
| 11 | 47.826 | 6.91 | 1.883 / 40.8 | element 6 |
| 12 | -68.507 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 24.007 | 1 | 1.91082 / 35.3 | element 7 |
| 15 | 14.117 | 5.6 | 1.6398 / 34.5 | element 8 |
| 16 | 291.885 | d16 | air |  |
| 17 | 45.984 | 4.52 | 1.53172 / 48.8 | element 9 |
| 18 | -29.858 | 0.9 | 1.91082 / 35.3 | element 10 |
| 19 | 83.23 | 0.15 | air |  |
| 20 | 31.063 | 4.41 | 1.59551 / 39.2 | element 11 |
| 21 | -49.772 | 1 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | -264.017 | 0.9 | 1.83481 / 42.7 | element 12 |
| 24 | 13.003 | 4.68 | 1.497 / 81.5 | element 13 |
| 25 | 123.013 | 0.15 | air |  |
| 26 | 21.41 | 5.96 | 1.497 / 81.5 | element 14 |
| 27 | -19.958 | 0.15 | air |  |
| 28 | -37.618 | 0.9 | 1.7725 / 49.6 | element 15 |
| 29 | 14.568 | 6.72 | 1.58313 / 59.4 | element 16 |
| 30 | -49.967 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.88342E-06 | -8.06096E-09 | 7.93046E-12 | -4.23301E-15 | 1.01688E-18 | 0 |
| 4 | -0.899792 | 2.3697E-06 | -2.99695E-08 | 3.31121E-11 | -9.56668E-14 | 1.00875E-16 | 0 |
| 6 | -1.27164 | 2.17641E-05 | -1.16704E-09 | 2.38004E-10 | -1.13731E-12 | 2.73008E-15 | -7.14368E-20 |
| 30 | 2.15251 | 1.73997E-05 | 2.42187E-08 | 1.49596E-10 | 7.48665E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.82 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.42 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.44 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.24 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.4 | mm | 0.246 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.87 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
