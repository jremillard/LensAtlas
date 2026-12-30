# Zoom lens, 13 elements, 9.16 to 35.3 mm, f/2.05 to 2.49

- lens: US6646814B2/example-9
- source: US6646814B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.16 to 35.3
- f_number: 2.05 to 2.49
- half_field_deg: 33.5 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 9.16 to 35.3 mm at f/2.05
to 2.49, with a half field of 33.5 to 9.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.16 | 2.054 | 33.5 | 0.8804 | 30.9303 | 11.1877 | 7.3958 | 5.566 | 1.239569 |
| 2 | 18.42 | 2.151 | 17.8 | 18.7111 | 13.0996 | 7.7807 | 7.945 | 8.4238 | 1.239494 |
| 3 | 35.3 | 2.489 | 9.5 | 29.552 | 2.2587 | 1.4564 | 10.4206 | 12.2724 | 1.239476 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.6817 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 45.6399 | 8.0814 | 1.618 / 63.33 | element 2 |
| 3 | 226.7373 | 0.2 | air |  |
| 4 | 49.1649 | 5.1284 | 1.60311 / 60.64 | element 3 |
| 5 | 119.8605 | d5 | air |  |
| 6 | 64.4681 | 1.7754 | 1.757 / 47.82 | element 4 |
| 7 | 12.8109 | 6.3325 | air |  |
| 8 | 276.8192 | 1.6461 | 1.84666 / 23.78 | element 5 |
| 9 | 41.3351 | 2.5797 | air |  |
| 10 | -78.8208 | 1.25 | 1.48749 / 70.21 | element 6 |
| 11 | 17.5742 | 5.4681 | 1.80518 / 25.42 | element 7 |
| 12 | 210.1617 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 26.9931 | 2.55 | 1.80518 / 25.42 | element 8 |
| 15 | 53.7813 | 2.427 | air |  |
| 16 | 22.0535 | 3.3878 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -92.9959 | 0.15 | air |  |
| 18 | 39.6778 | 0.9895 | 1.80518 / 25.42 | element 10 |
| 19 | 15.4071 | d19 | air |  |
| 20 | -10.1173 | 1.0337 | 1.80518 / 25.42 | element 11 |
| 21 | -19.4244 | 3.3259 | 1.618 / 63.33 | element 12 |
| 22 | -11.6334 | 0.15 | air |  |
| 23 | 24.8042 | 4.6073 | 1.497 / 81.54 | element 13 |
| 24 | -28.4393 | d24 | air | asphere |
| 25 | infinity | 17 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.75 | 1.523 / 55 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -2.1816E-05 | 9.8035E-08 | -2.5355E-09 | 1.9054E-11 |
| 24 | 0 | 3.0621E-05 | 6.6393E-08 | -1.0798E-09 | 5.0284E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.16 | mm | 0.0366 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 18.42 | mm | 0.0737 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 35.3 | mm | 0.141 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
