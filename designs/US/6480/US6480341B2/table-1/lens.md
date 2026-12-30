# Zoom lens, 8 elements, 25.2 to 66.5 mm, f/4.1 to 7.5

- lens: US6480341B2/table-1
- source: US6480341B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.2 to 66.5
- f_number: 4.1 to 7.5
- half_field_deg: 41.6 to 17.605
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 25.2 to 66.5 mm at f/4.1 to 7.5, with a half
field of 41.6 to 17.605 degrees. The table gives 4 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 25.2 | 4.1 | 41.6 | 2.8376 | 2.4413 | 9.2832 | 7.634745 |
| 2 | 38 | 5.43 | 29.27 | 6.1764 | 1.9145 | 4.6885 | 19.969602 |
| 3 | 50 | 6.35 | 22.93 | 10.1443 | 1.1651 | 2.9393 | 28.854082 |
| 4 | 66.5 | 7.5 | 17.605 | 14.9116 | 0.4196 | 1.4707 | 39.711269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.9297 | 0.9 | 1.8061 / 33.28 | element 1 |
| 2 | 4127.6121 | 0.1 | air |  |
| 3 | 32.3347 | 2.3496 | 1.58913 / 61.24 | element 2 |
| 4 | -207.2232 | d4 | air |  |
| 5 | -20.1825 | 0.8 | 1.8042 / 46.51 | element 3, asphere |
| 6 | 23.5388 | 0.1 | air |  |
| 7 | 14.3409 | 1.339 | 1.80518 / 25.46 | element 4 |
| 8 | 24.8834 | d8 | air |  |
| 9 | infinity | 0.85 | air | stop |
| 10 | 15.1345 | 1.5 | 1.92286 / 20.88 | element 5 |
| 11 | 9.2552 | 3.3849 | 1.7433 / 49.23 | element 6 |
| 12 | -17.6535 | d12 | air | asphere |
| 13 | -32.8888 | 3.5 | 1.68893 / 31.16 | element 7, asphere |
| 14 | -15.3882 | 2.6668 | air |  |
| 15 | -9.7543 | 1 | 1.7725 / 49.61 | element 8 |
| 16 | -139.0915 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.9263E-05 | 1.1903E-06 | -7.565E-08 | 1.3919E-09 |
| 12 | 2.346 | 1.7152E-04 | 4.5571E-07 | 1.952E-08 | -1.8749E-10 |
| 13 | -3.7617 | 7.0681E-05 | -1.2571E-06 | 2.2397E-08 | -1.0092E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.2 | mm | 0.101 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.6344 | mm | 0.0305 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.9689 | mm | 0.0799 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.8529 | mm | 0.115 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 66.5 | mm | 0.266 | printed | lens table of Table 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 39.7095 | mm | 0.159 | printed | lens table of Table 1 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 4 |  | 99.303 | mm | 0.794 | printed | lens table of Table 1 in text.md |
| f_g2 | focal length, second group, surfaces 5 to 8 |  | -19.747 | mm | 0.158 | printed | lens table of Table 1 in text.md |
| f_g3 | focal length, third group, surfaces 10 to 12 |  | 12.638 | mm | 0.101 | printed | lens table of Table 1 in text.md |
| f_g4 | focal length, fourth group, surfaces 13 to 16 |  | -21.81 | mm | 0.174 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
