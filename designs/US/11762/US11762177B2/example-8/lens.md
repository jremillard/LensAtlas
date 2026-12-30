# Zoom lens, 19 elements, 4.5 to 175.98 mm, f/1.65 to 4.94

- lens: US11762177B2/example-8
- source: US11762177B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 175.98
- f_number: 1.65 to 4.94
- half_field_deg: 35.41 to 1.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.5 to 175.98 mm at
f/1.65 to 4.94, with a half field of 35.41 to 1.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.65 | 35.41 | 0.65 | 47.8 | 9.14 | 1.99 | 3.5 | 5.418169 |
| 2 | 50.6 | 3.1 | 3.62 | 38.37 | 10.08 | 2.4 | 8.43 | 3.8 | 5.411904 |
| 3 | 175.98 | 4.94 | 1.04 | 46.65 | 1.8 | 1.4 | 1.99 | 11.24 | 5.37566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.601 | 1.48 | 1.804 / 46.5 | element 1 |
| 2 | 43.246 | 5.96 | 1.497 / 81.5 | element 2 |
| 3 | -1333.376 | 0.15 | air |  |
| 4 | 96.543 | 1.32 | 1.6968 / 55.5 | element 3 |
| 5 | 35.103 | 5.67 | 1.497 / 81.5 | element 4 |
| 6 | 709.98 | 0.15 | air |  |
| 7 | 35.264 | 5.37 | 1.497 / 81.5 | element 5 |
| 8 | 897.777 | d8 | air |  |
| 9 | 100.464 | 0.72 | 1.83481 / 42.7 | element 6 |
| 10 | 8.377 | 3.56 | air |  |
| 11 | -97.297 | 0.52 | 1.7725 / 49.6 | element 7 |
| 12 | 18.917 | 2.61 | air |  |
| 13 | -16.315 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | -952.924 | 0.1 | air |  |
| 15 | 33.316 | 2.9 | 1.85478 / 24.8 | element 9 |
| 16 | -25.188 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 14.745 | 5.29 | 1.497 / 81.5 | element 10 |
| 19 | 82.484 | 3.33 | air |  |
| 20 | 13.718 | 4.18 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 70.8 | 0.54 | air | asphere |
| 22 | 874.018 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 9.942 | 5.03 | 1.497 / 81.5 | element 13 |
| 24 | -59.73 | 0.15 | air |  |
| 25 | 19.698 | 3.47 | 1.497 / 81.5 | element 14 |
| 26 | -11.743 | 0.5 | 1.713 / 53.9 | element 15 |
| 27 | -48.168 | d27 | air |  |
| 28 | 2095.961 | 1.51 | 1.95906 / 17.5 | element 16 |
| 29 | -13.675 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 8.539 | d30 | air |  |
| 31 | 10.849 | 4.3 | 1.60311 / 60.6 | element 18 |
| 32 | -8.875 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -15.742 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.58093 | 1.16634E-05 | 2.6479E-07 | -5.72607E-09 | 3.75124E-12 |
| 21 | 0 | 6.45917E-05 | 5.17998E-07 | -2.1403E-08 | 1.62997E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 50.6 | mm | 0.202 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 175.98 | mm | 0.704 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.088 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
