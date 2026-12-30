# Zoom lens, 18 elements, 4.2 to 166 mm, f/1.65 to 4.94

- lens: US11762177B2/example-1
- source: US11762177B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 166
- f_number: 1.65 to 4.94
- half_field_deg: 37.28 to 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 4.2 to 166 mm at f/1.65
to 4.94, with a half field of 37.28 to 1.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.65 | 37.28 | 0.6 | 41.29 | 16.33 | 2.5 | 2.1 | 5.477694 |
| 2 | 42.74 | 3 | 4.28 | 33.23 | 8.66 | 7.24 | 9.57 | 4.11 | 5.476221 |
| 3 | 166 | 4.94 | 1.1 | 40.4 | 1.49 | 1.4 | 5.36 | 14.17 | 5.456336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.716 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 39.73 | 7.36 | 1.497 / 81.5 | element 2 |
| 3 | -194.129 | 0.15 | air |  |
| 4 | 43.649 | 5.18 | 1.497 / 81.5 | element 3 |
| 5 | -579.228 | 0.1 | air |  |
| 6 | 42.023 | 3.56 | 1.497 / 81.5 | element 4 |
| 7 | 164.028 | d7 | air |  |
| 8 | 172.944 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 8.884 | 3.62 | air |  |
| 10 | -136.311 | 0.6 | 1.804 / 46.5 | element 6 |
| 11 | 26.823 | 2.02 | air |  |
| 12 | -22.875 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 159.645 | 0.09 | air |  |
| 14 | 28.832 | 1.99 | 1.95906 / 17.5 | element 8 |
| 15 | -67.514 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.319 | 4.49 | 1.497 / 81.5 | element 9 |
| 18 | 62.84 | 3.9 | air |  |
| 19 | 10.496 | 5.12 | 1.497 / 81.5 | element 10, asphere |
| 20 | 399.925 | 0.92 | air | asphere |
| 21 | -44.767 | 0.7 | 1.83481 / 42.7 | element 11 |
| 22 | 10.801 | 0.73 | air |  |
| 23 | 17.475 | 0.6 | 1.834 / 37.2 | element 12 |
| 24 | 11.18 | 3.33 | 1.497 / 81.5 | element 13 |
| 25 | -34.733 | 1.77 | air |  |
| 26 | 12.068 | 2.6 | 1.497 / 81.5 | element 14 |
| 27 | -69.252 | d27 | air |  |
| 28 | -2773.781 | 1.21 | 1.95906 / 17.5 | element 15 |
| 29 | -18.877 | 0.4 | 1.90525 / 35 | element 16 |
| 30 | 9.637 | d30 | air |  |
| 31 | 11.446 | 0.6 | 1.84666 / 23.8 | element 17 |
| 32 | 7.097 | 4.84 | 1.71999 / 50.2 | element 18 |
| 33 | -29.99 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.876433 | 7.71609E-05 | 4.45837E-07 | 3.45861E-09 |
| 20 | 0 | 1.34956E-04 | -3.45989E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.49 | mm | 0.022 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 42.74 | mm | 0.171 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.49 | mm | 0.022 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 166 | mm | 0.664 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.49 | mm | 0.083 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
