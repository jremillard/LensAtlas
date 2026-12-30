# Zoom lens, 4 elements, 5.5 to 22 mm, f/2.84 to 5.53

- lens: US7212242B2/example-7
- source: US7212242B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 22
- f_number: 2.84 to 5.53
- half_field_deg: 31.1 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.5 to 22 mm at f/2.84 to 5.53, with a half
field of 31.1 to 8.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.5 | 2.84 | 31.1 | 23.03 | 9.02 |
| 2 | 11 | 3.73 | 16.8 | 8.67 | 13.72 |
| 3 | 22 | 5.53 | 8.6 | 1.49 | 23.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.529 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 6.338 | 2.02 | air | asphere |
| 3 | 9.087 | 2.14 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 25.643 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.591 | 3.76 | 1.497 / 81.54 | element 3, asphere |
| 7 | -19.255 | 0 | air | asphere |
| 8 | 13.328 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 6.34 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.90799E-04 | -1.17782E-05 | 4.88182E-08 |
| 2 | 0 | -4.06939E-04 | 4.52557E-05 | -1.51312E-06 |
| 3 | 0 | -1.03153E-03 | 2.22306E-05 | -2.57487E-07 |
| 4 | 0 | -5.5636E-04 | 4.49314E-06 | 1.08906E-08 |
| 6 | 0 | -5.80555E-04 | -3.39765E-06 | -2.44132E-06 |
| 7 | 0 | 2.25406E-03 | -2.80904E-04 | 1.27498E-05 |
| 8 | 0 | 2.85554E-03 | -2.15203E-04 | 8.69324E-06 |
| 9 | 0 | 3.48116E-03 | 3.63247E-06 | 1.69137E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
