# Zoom lens, 5 elements, 4.485 to 17.467 mm, f/2.605 to 5.241

- lens: US8760769B2/example-2
- source: US8760769B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.485 to 17.467
- f_number: 2.605 to 5.241
- half_field_deg: 31.98 to 9.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 5 elements and 8 aspheric
surfaces. The focal length is 4.485 to 17.467 mm at f/2.605 to 5.241, with a half field of 31.98 to
9.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.485 | 2.605 | 31.98 | 1 | 16.3 | 3.2 |
| 2 | 11.11 | 4.034 | 14.15 | 6.595 | 3.727 | 10.177 |
| 3 | 17.467 | 5.241 | 9.11 | 3.17 | 1.583 | 15.747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.252 | 0.8 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 8.793 | 5.13 | air | asphere |
| 3 | infinity | 10.1 | 1.713 / 53.9 |  |
| 4 | infinity | d4 | air |  |
| 5 | 15.773 | 1.5 | 1.585 / 29 | element 2, asphere |
| 6 | -143.706 | 0.7 | air | asphere |
| 7 | -9.022 | 0.7 | 1.618 / 63.4 | element 3 |
| 8 | 21.266 | d8 | air |  |
| 9 | infinity | 0.15 | air | stop |
| 10 | 3.837 | 2.4 | 1.497 / 81.6 | element 4, asphere |
| 11 | -14.744 | 0.07 | air | asphere |
| 12 | 8.788 | 0.7 | 1.585 / 29 | element 5, asphere |
| 13 | 4.171 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 15 | infinity | 6.9336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3232422 | 1.579793E-04 | -3.11378E-07 | 3.276658E-09 | 3.59564E-11 | 0 | 0 | 0 |
| 2 | -0.05487345 | 1.561082E-05 | 3.196792E-07 | 0 | 0 | 0 | 0 | 0 |
| 5 | -2 | -6.620709E-04 | -2.401432E-05 | -1.126251E-06 | 3.272483E-08 | 2.891937E-09 | -1.845412E-11 | 0 |
| 6 | 0.5 | -9.941032E-04 | -4.425167E-05 | 3.365067E-07 | 8.68514E-08 | 0 | 0 | 0 |
| 10 | -0.7513911 | 8.051168E-04 | -5.649812E-06 | 0 | 0 | 0 | 0 | 0 |
| 11 | -0.1729905 | 0 | 2.246011E-07 | 6.870985E-08 | 2.600986E-08 | 0 | 0 | 0 |
| 12 | -1.886715 | 5.796865E-05 | -3.768984E-07 | -1.083125E-06 | -2.964459E-07 | 0 | 0 | 0 |
| 13 | 0.9478743 | 1.30917E-03 | 1.5306E-04 | -3.04622E-06 | -2.988755E-07 | 1.046141E-07 | -1.838972E-09 | -3.830619E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.485 | mm | 0.0179 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.11 | mm | 0.0444 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.467 | mm | 0.0699 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.9336 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.9336 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.9336 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
