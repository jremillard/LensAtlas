# Zoom lens, 8 elements, 38.9 to 131 mm, f/4.86 to 11.59

- lens: US6327100B1/example-1
- source: US6327100B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131
- f_number: 4.86 to 11.59
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.9 to 131 mm at f/4.86 to 11.59. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.86 | not given | 2 | 9.99976 | 7.123844 |
| 2 | 68 | 7.08 | not given | 6.82366 | 5.08982 | 23.170616 |
| 3 | 131 | 11.59 | not given | 11.10539 | 0.95 | 56.122689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3217 | 2.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | -43.4496 | 0.1 | air |  |
| 3 | -45.6229 | 1 | 1.8044 / 39.59 | element 2 |
| 4 | 54.9597 | d4 | air |  |
| 5 | -19.1025 | 1.0564 | 1.72916 / 54.68 | element 3, asphere |
| 6 | -40.414 | 0.8218 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 23.0124 | 1.708 | 1.788 / 47.37 | element 4 |
| 9 | 11.3881 | 3.4132 | 1.51633 / 64.14 | element 5 |
| 10 | -14.6457 | d10 | air | asphere |
| 11 | -9.1999 | 0.75 | 1.788 / 47.37 | element 6, asphere |
| 12 | -42.2203 | 0.11 | air |  |
| 13 | -47.3194 | 3.88 | 1.72151 / 29.23 | element 7 |
| 14 | -15.7864 | 0.45 | air |  |
| 15 | -12.3668 | 1.5 | 1.497 / 81.54 | element 8, asphere |
| 16 | -81.3068 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.6134E-07 | -6.5641E-08 | 2.433E-09 | -1.2582E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 8.1012E-05 | -9.2536E-07 | 2.4306E-08 | -1.1943E-09 |
| 11 | 0 | 6.2104E-05 | -2.445E-06 | 7.1762E-08 | -7.7274E-10 |
| 15 | 0 | 7.9945E-05 | 9.1737E-07 | -6.5183E-09 | 4.7491E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.12 | mm | 0.0285 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.17 | mm | 0.0927 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.13 | mm | 0.225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
