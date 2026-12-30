# Zoom lens, 18 elements, 4.19 to 207.26 mm, f/1.65 to 5.77

- lens: US11762177B2/example-7
- source: US11762177B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 207.26
- f_number: 1.65 to 5.77
- half_field_deg: 37.38 to 0.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 4.19 to 207.26 mm at
f/1.65 to 5.77, with a half field of 37.38 to 0.88 degrees. The table gives 3 positions.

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
| 1 | 4.19 | 1.65 | 37.38 | 0.92 | 43.09 | 27.01 | 2.61 | 2.09 | 4.69597 |
| 2 | 38.51 | 3.09 | 4.75 | 33.56 | 10.45 | 18.2 | 6.61 | 6.89 | 4.702526 |
| 3 | 207.26 | 5.77 | 0.88 | 40.72 | 3.29 | 4.09 | 2.67 | 24.95 | 4.732729 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.197 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 40.786 | 10.69 | 1.497 / 81.5 | element 2 |
| 3 | -234.581 | 0.15 | air |  |
| 4 | 45.549 | 6.8 | 1.497 / 81.5 | element 3 |
| 5 | -370.602 | 0.1 | air |  |
| 6 | 47.545 | 3.71 | 1.497 / 81.5 | element 4 |
| 7 | 153.523 | d7 | air |  |
| 8 | 163.141 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 9.239 | 4.22 | air |  |
| 10 | -755.048 | 0.6 | 1.804 / 46.5 | element 6 |
| 11 | 41.282 | 1.65 | air |  |
| 12 | -34.651 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 60.533 | 0.04 | air |  |
| 14 | 21.661 | 2.87 | 1.95906 / 17.5 | element 8 |
| 15 | 176.665 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.632 | 4.77 | 1.43875 / 94.9 | element 9 |
| 18 | 58.133 | 4.28 | air |  |
| 19 | 10.283 | 5.24 | 1.43875 / 94.9 | element 10, asphere |
| 20 | 92.592 | 1.1 | air | asphere |
| 21 | -58.282 | 0.7 | 1.64 / 60.1 | element 11 |
| 22 | 10.947 | 0.94 | air |  |
| 23 | 22.419 | 0.6 | 1.64 / 60.1 | element 12 |
| 24 | 10.566 | 4.2 | 1.43875 / 94.9 | element 13 |
| 25 | -26.885 | 2.28 | air |  |
| 26 | 10.292 | 3.07 | 1.43875 / 94.9 | element 14 |
| 27 | 79.393 | d27 | air |  |
| 28 | 140.722 | 1.11 | 1.95906 / 17.5 | element 15 |
| 29 | -277.882 | 0.4 | 1.90525 / 35 | element 16 |
| 30 | 9.986 | d30 | air |  |
| 31 | 10.491 | 0.6 | 1.84666 / 23.8 | element 17 |
| 32 | 7.934 | 4.78 | 1.6968 / 55.5 | element 18 |
| 33 | -52.312 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -1.58516 | 1.64094E-04 | 3.2017E-07 | 6.36155E-09 |
| 20 | 0 | 1.37584E-04 | 5.19101E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.72 | mm | 0.031 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 38.51 | mm | 0.154 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.72 | mm | 0.0193 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 207.26 | mm | 0.829 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.72 | mm | 0.104 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
