# Zoom lens, 21 elements, 72.098 to 193.969 mm, f/4.09 to 4.15

- lens: US9423598B2/example-3
- source: US9423598B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.098 to 193.969
- f_number: 4.09 to 4.15
- half_field_deg: 16.97 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and optical apparatus". It has 21
elements and one aspheric surface. The focal length is 72.098 to 193.969 mm at f/4.09 to 4.15, with
a half field of 16.97 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 24 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 | d26 | d29 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.0978 | 4.0949 | 16.9716 | 1.6826 | 25.3374 | 22 | 7.0065 | 8.9636 | 40.63306 |
| 2 | 104.9953 | 3.9668 | 11.6471 | 25.5853 | 20.888 | 2.5467 | 4.2392 | 11.7309 | 40.555328 |
| 3 | 193.9693 | 4.1501 | 6.2203 | 45.02 | 1.5 | 2.5 | 2 | 13.9701 | 40.598664 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.127 | 2 | 2.001 / 29.1 | element 1 |
| 2 | 71.8111 | 0.15 | air |  |
| 3 | 69.364 | 7.77 | 1.437 / 95.1 | element 2, asphere |
| 4 | -1134.6163 | 0.15 | air |  |
| 5 | 57.0637 | 7.35 | 1.437 / 95.1 | element 3 |
| 6 | 257.4097 | d6 | air |  |
| 7 | -243.0669 | 1.3 | 1.91082 / 35.3 | element 4 |
| 8 | 39.1217 | 6.65 | air |  |
| 9 | -151.5056 | 1.25 | 1.497 / 81.6 | element 5 |
| 10 | 43.9589 | 3.68 | 1.92286 / 20.9 | element 6 |
| 11 | -15626.9104 | 2 | air |  |
| 12 | -68.963 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | -370.6611 | d13 | air |  |
| 14 | -472.0614 | 2.36 | 1.83481 / 42.7 | element 8 |
| 15 | -86.732 | 0.15 | air |  |
| 16 | 103.6921 | 3.27 | 1.63854 / 55.5 | element 9 |
| 17 | -95.9046 | 1.4 | 1.92286 / 20.9 | element 10 |
| 18 | -476.7769 | d18 | air |  |
| 19 | 40.4601 | 2.73 | 1.7495 / 35 | element 11 |
| 20 | 863.4534 | 0.15 | air |  |
| 21 | 27.6913 | 4.6 | 1.497 / 81.6 | element 12 |
| 22 | infinity | 1.25 | 1.90366 / 31.3 | element 13 |
| 23 | 25.974 | 6 | air |  |
| 24 | infinity | 0.5 | air | stop |
| 25 | 53.6653 | 2.8 | 1.497 / 81.6 | element 14 |
| 26 | -346.6466 | d26 | air |  |
| 27 | 284.4262 | 2.4 | 1.84666 / 23.8 | element 15 |
| 28 | -49.7983 | 0.8 | 1.744 / 44.7 | element 16 |
| 29 | 30.4894 | d29 | air |  |
| 30 | 37.4644 | 4.57 | 1.55332 / 71.7 | element 17 |
| 31 | -78.275 | 0.9 | 1.92286 / 20.9 | element 18 |
| 32 | -177.7535 | 3.5 | air |  |
| 33 | 38.1813 | 1 | 1.5168 / 64.2 | element 19 |
| 34 | 31.1392 | 3.35505 | air |  |
| 35 | -313.6007 | 3.44667 | 1.60342 / 38 | element 20 |
| 36 | -34.371 | 3.75014 | air |  |
| 37 | -34.027 | 1 | 1.713 / 53.9 | element 21 |
| 38 | 247.5257 | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.35639E-06 | 1.64602E-09 | -6.6559E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0978 | mm | 0.288 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 104.9953 | mm | 0.42 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 193.9693 | mm | 0.776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
