# Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.78 to 4.49

- lens: US6483648B1/example-13
- source: US6483648B1
- example: Example 13, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.55 to 140.01
- f_number: 3.78 to 4.49
- half_field_deg: 36.85 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.55 to 140.01 mm at f/3.78 to 4.49, with a half field of
36.85 to 4.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.55 | 3.777 | 36.85 | 0.778 | 27.986 | 10.827 | 2.034 | 10.101 | 32.494492 |
| 2 | 46.78 | 3.995 | 12.1 | 22.488 | 5.791 | 15.345 | 2.114 | 7.132 | 56.259908 |
| 3 | 140.01 | 4.486 | 4.1 | 43.818 | 0.1 | 24.345 | 0.33 | 4.676 | 56.431701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.253 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 54.366 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -726.787 | 0.1 | air |  |
| 4 | 48.804 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 157.176 | d5 | air |  |
| 6 | 92.29 | 0.85 | 1.801 / 34.97 | element 4, asphere |
| 7 | 15.216 | 6.827 | air |  |
| 8 | -29.675 | 0.85 | 1.744 / 44.78 | element 5, asphere |
| 9 | 20.119 | 0.1 | air |  |
| 10 | 20.429 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -31.752 | 1.748 | air |  |
| 12 | -17.416 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | -63.633 | d13 | air |  |
| 14 | infinity | 0.862 | air | stop |
| 15 | 23.893 | 3.75 | 1.497 / 81.54 | element 8, asphere |
| 16 | -32.227 | d16 | air |  |
| 17 | -20.715 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | 72.399 | d18 | air |  |
| 19 | 34.516 | 4 | 1.497 / 81.54 | element 10 |
| 20 | -15.986 | 0.6 | 1.80518 / 25.42 | element 11 |
| 21 | -21.973 | d21 | air |  |
| 22 | 30.431 | 3.605 | 1.497 / 81.54 | element 12, asphere |
| 23 | -93.324 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.5498E-06 | 2.1901E-08 | 3.7413E-11 | 0 |
| 8 | 0 | 5.7125E-06 | -1.8826E-08 | -1.2043E-09 | 8.1735E-12 |
| 15 | 0 | -1.5544E-05 | -1.2826E-08 | 4.4582E-10 | -4.685E-12 |
| 22 | 0 | 3.1293E-06 | 1.389E-08 | 1.2058E-10 | 1.5944E-13 |
| 23 | 0 | 2.6066E-05 | 2.1615E-08 | 1.9517E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.55 | mm | 0.0582 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.496 | mm | 0.13 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 46.78 | mm | 0.187 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.263 | mm | 0.225 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 140.01 | mm | 0.56 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.43 | mm | 0.226 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
