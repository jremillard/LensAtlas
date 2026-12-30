# Zoom lens, 19 elements, 4.3 to 168.08 mm, f/1.64 to 4.34

- lens: US11391932B2/example-4
- source: US11391932B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 168.08
- f_number: 1.64 to 4.34
- half_field_deg: 36.66 to 1.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.3 to 168.08 mm at
f/1.64 to 4.34, with a half field of 36.66 to 1.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 1.64 | 36.66 | 0.65 | 59.74 | 2.06 | 2.34 | 5.417181 |
| 2 | 52.17 | 3.01 | 3.51 | 38.37 | 12.17 | 9.17 | 5.09 | 5.421475 |
| 3 | 168.08 | 4.34 | 1.09 | 46.65 | 1.8 | 6.01 | 10.33 | 5.415706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.127 | 1.48 | 1.804 / 46.5 | element 1 |
| 2 | 42.052 | 8.35 | 1.497 / 81.5 | element 2 |
| 3 | 505.514 | 0.15 | air |  |
| 4 | 96.024 | 1.32 | 1.6968 / 55.5 | element 3 |
| 5 | 39.588 | 6.86 | 1.497 / 81.5 | element 4 |
| 6 | -7434.903 | 0.15 | air |  |
| 7 | 36.783 | 6.11 | 1.497 / 81.5 | element 5 |
| 8 | 1136.101 | d8 | air |  |
| 9 | 92.217 | 0.72 | 1.83481 / 42.7 | element 6 |
| 10 | 8.606 | 4.84 | air |  |
| 11 | -47.246 | 0.52 | 1.7725 / 49.6 | element 7 |
| 12 | 27.79 | 3.04 | air |  |
| 13 | -14.754 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | -86.36 | 0.1 | air |  |
| 15 | 59.602 | 3.2 | 1.85478 / 24.8 | element 9 |
| 16 | -23.483 | d16 | air |  |
| 17 | 13.038 | 6.68 | 1.497 / 81.5 | element 10 |
| 18 | 139.459 | 1.24 | air |  |
| 19 | 14.135 | 2.71 | 1.62263 / 58.2 | element 11, asphere |
| 20 | 27.926 | 1.06 | air | asphere |
| 21 | 120.076 | 0.6 | 1.74951 / 35.3 | element 12 |
| 22 | 10.007 | 5.21 | 1.497 / 81.5 | element 13 |
| 23 | -42.195 | 0.15 | air |  |
| 24 | 22.344 | 3.5 | 1.497 / 81.5 | element 14 |
| 25 | -10.985 | 0.5 | 1.713 / 53.9 | element 15 |
| 26 | -60.372 | 0.15 | air |  |
| 27 | infinity | d27 | air | stop |
| 28 | -81.206 | 1.76 | 1.95906 / 17.5 | element 16 |
| 29 | -10.451 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 9.188 | d30 | air |  |
| 31 | 11.778 | 4.2 | 1.60311 / 60.6 | element 18 |
| 32 | -6.99 | 0.5 | 1.85478 / 24.8 | element 19 |
| 33 | -12.534 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -0.434602 | 1.3041E-06 | 1.65807E-07 | -8.55378E-09 | -7.6458E-12 |
| 20 | 0 | 7.32377E-05 | 7.04172E-07 | -2.00763E-08 | 1.62997E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.41 | mm | 0.0216 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 52.17 | mm | 0.209 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.41 | mm | 0.0261 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 168.08 | mm | 0.672 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.41 | mm | 0.084 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
