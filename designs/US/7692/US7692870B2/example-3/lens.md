# Zoom lens, 13 elements, 1 to 18.778 mm, f/2.87 to 4.46

- lens: US7692870B2/example-3
- source: US7692870B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 18.778
- f_number: 2.87 to 4.46
- half_field_deg: 37.31 to 2.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 1 to 18.778 mm at f/2.87 to 4.46, with a half
field of 37.31 to 2.18 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d19 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.31 | 0.14 | 7.357 | 1.348 | 0.397 | 1.947 | 1.526 | 0.220326 |
| 2 | 2.614 | 3.7 | 15.445 | 2.292 | 3.804 | 0.028 | 1.903 | 1.066 | 2.408 | 0.218661 |
| 3 | 7.091 | 3.61 | 5.855 | 5.207 | 1.447 | 0.435 | 2.506 | 0.54 | 2.933 | 0.217706 |
| 4 | 18.778 | 4.46 | 2.18 | 6.765 | 0.774 | 0.134 | 2.807 | 2.023 | 1.45 | 0.209106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.315 | 0.354 | 1.90366 / 31.1 | element 1 |
| 2 | 6.572 | 0.981 | 1.497 / 81.6 | element 2 |
| 3 | 37.374 | 0.037 | air |  |
| 4 | 14.082 | 0.315 | 1.603 / 65.5 | element 3 |
| 5 | 28.007 | 0.037 | air |  |
| 6 | 6.613 | 0.563 | 1.603 / 65.5 | element 4 |
| 7 | 43.947 | d7 | air |  |
| 8 | 12.329 | 0.136 | 1.755 / 52.3 | element 5 |
| 9 | 1.589 | 1.022 | air |  |
| 10 | -6.847 | 0.112 | 1.755 / 52.3 | element 6 |
| 11 | 4.35 | 0.071 | air |  |
| 12 | 3.047 | 0.418 | 1.92286 / 20.8 | element 7 |
| 13 | 9.548 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 2.723 | 0.746 | 1.618 / 63.4 | element 8, asphere |
| 16 | -6.505 | 0.173 | air |  |
| 17 | 2.177 | 0.373 | 1.603 / 65.5 | element 9 |
| 18 | 10.138 | 0.112 | 1.8061 / 33.3 | element 10 |
| 19 | 1.679 | d19 | air |  |
| 20 | -4.663 | 0.112 | 1.7495 / 35.3 | element 11 |
| 21 | -6.665 | d21 | air |  |
| 22 | 3.294 | 0.468 | 1.58913 / 61.3 | element 12, asphere |
| 23 | -3.997 | 0.103 | 1.92286 / 20.8 | element 13 |
| 24 | -5.868 | d24 | air |  |
| 25 | infinity | 0.267 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.1697 | -8.20141E-03 | 1.28802E-04 | -1.10335E-03 | 9.2558E-04 |
| 22 | -2.0657 | 7.93996E-04 | 2.81684E-03 | -2.51941E-03 | 8.03339E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.614 | mm | 0.0105 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.091 | mm | 0.0284 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 18.778 | mm | 0.0751 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
