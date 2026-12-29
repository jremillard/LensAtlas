# Zoom lens, 8 elements, 4.45 to 12.7 mm, f/2.84 to 2.9

- lens: US6721106B2/example-1
- source: US6721106B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.84 to 2.9
- half_field_deg: 37.9 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 8 elements and 5
aspheric surfaces. The focal length is 4.45 to 12.7 mm at f/2.84 to 2.9, with a half field of 37.9
to 14.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.84 | 37.9 | 3.275 | 14.44 | 1.283 | 2.774 | 1.20161 |
| 2 | 7.8 | 2.84 | 23.4 | 6.628 | 6.151 | 8.292 | 0.7 | 1.204655 |
| 3 | 12.7 | 2.9 | 14.45 | 5 | 2.201 | 13.78 | 0.79 | 1.207952 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.401 | 0.8 | 1.54072 / 47.22 | element 1 |
| 2 | 5.94 | d2 | air |  |
| 3 | -46.268 | 0.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | 7.744 | 1.115 | air | asphere |
| 5 | 10.618 | 1.784 | 1.84666 / 23.82 | element 3 |
| 6 | 29.518 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 10.096 | 1.673 | 1.7545 / 51.57 | element 4 |
| 9 | 35.493 | 0.1 | air |  |
| 10 | 6.646 | 2.391 | 1.7545 / 51.57 | element 5 |
| 11 | 42.505 | 0.436 | air |  |
| 12 | 372.791 | 0.8 | 1.84666 / 23.82 | element 6 |
| 13 | 5.188 | 0.8 | air |  |
| 14 | 6.476 | 2.091 | 1.522 / 52.2 | element 7 |
| 15 | 43.112 | d15 | air | asphere |
| 16 | -50 | 2.639 | 1.7545 / 51.57 | element 8, asphere |
| 17 | -9.674 | d17 | air | asphere |
| 18 | infinity | 2 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.6858E-04 | -2.5227E-05 | 4.1627E-07 |
| 4 | 0 | 2.7983E-04 | -3.3808E-05 | 4.3681E-07 |
| 15 | 0 | 1.4395E-03 | 2.171E-05 | 1.3202E-06 |
| 16 | 0 | -3.9894E-04 | -4.1378E-05 | 1.9806E-06 |
| 17 | 0 | 2.751E-04 | -4.6341E-05 | 1.7216E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
