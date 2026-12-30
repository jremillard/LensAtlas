# Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.608 to 4.489

- lens: US6417973B2/example-15
- source: US6417973B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.608 to 4.489
- half_field_deg: 29.1 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 3 aspheric surfaces. The focal length is 4.5 to 12.9 mm at f/2.608 to 4.489, with a
half field of 29.1 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50018 | 2.6082 | 29.1 | 15.0839 | 2.53628 | 0.92173 | 1.210013 |
| 2 | 8.68952 | 3.4008 | 16.1 | 4.40851 | 6.90868 | 1.55996 | 1.210048 |
| 3 | 12.8998 | 4.4891 | 11 | 1.5 | 13.07068 | 0.99972 | 1.209992 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.3386 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 7.9569 | 0.5 | air | asphere |
| 3 | 12.9234 | 0.7 | 1.8061 / 40.92 | element 2 |
| 4 | 5.6199 | 1.3 | air |  |
| 5 | 7.6443 | 1.8 | 1.84666 / 23.78 | element 3 |
| 6 | 20.9906 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 6.12 | 2.5 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -12 | 0.7 | 1.80518 / 25.42 | element 5 |
| 10 | 10.6145 | 0.5 | air |  |
| 11 | 12.5527 | 0.7 | 1.801 / 34.97 | element 6 |
| 12 | 5.4 | 2 | 1.6935 / 53.21 | element 7 |
| 13 | 26.5712 | d13 | air | asphere |
| 14 | 13.748 | 1.8 | 1.60311 / 60.64 | element 8 |
| 15 | -31.8437 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.6019E-04 | -2.9205E-06 | -1.7745E-07 |
| 8 | 0 | -6.797E-05 | 3.2948E-06 | -8.4365E-07 |
| 13 | 0 | 1.6571E-03 | 5.7013E-05 | 1.8429E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50018 | mm | 0.018 | printed | lens table of Example 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2099 | mm | 0.006 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 8.68952 | mm | 0.0348 | printed | lens table of Example 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2099 | mm | 0.006 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 12.8998 | mm | 0.0516 | printed | lens table of Example 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2099 | mm | 0.00645 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
