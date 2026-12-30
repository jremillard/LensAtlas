# Zoom lens, 7 elements, 4.43 to 21.04 mm

- lens: US9069159B2/table-7
- source: US9069159B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 21.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Zoom lens". It has 7 elements
and 7 aspheric surfaces. The focal length is 4.43 to 21.04 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.43 | not given | not given | 11.9509 | 3.7601 | 1.2137 |
| 2 | 9.73 | not given | not given | 3.4759 | 6.3573 | 3.5726 |
| 3 | 21.04 | not given | not given | 0.7 | 18.5324 | 2.1267 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260 | 0.6 | 1.87 / 41 | element 1 |
| 2 | 6.731 | 1.9 | air | asphere |
| 3 | 52.917 | 1.65 | 1.74 / 28.3 | element 2 |
| 4 | -9.495 | 0.1 | air |  |
| 5 | -7.715 | 0.6 | 1.6 / 62 | element 3, asphere |
| 6 | -416.65 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.896 | 1.346 | 1.6 / 68 | element 4, asphere |
| 9 | -62.185 | 0.1 | air | asphere |
| 10 | 7.956 | 1.69 | 1.89 / 41 | element 5 |
| 11 | -91.733 | 0.1 | air |  |
| 12 | 678.344 | 1.579 | 1.83 / 24 | element 6 |
| 13 | 3.579 | d13 | air | asphere |
| 14 | 60 | 1.6 | 1.6 / 68 | element 7, asphere |
| 15 | -15.854 | d15 | air | asphere |
| 16 | infinity | 0.72 | 1.51633 / 64.142 |  |
| 17 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.148707249 | 5.32394E-04 | 2.68517E-05 | -1.1304E-07 | 1.69928E-08 | 3.88981E-09 | 0 | 0 |
| 5 | 0.000656538 | 1.091214E-03 | -9.82418E-05 | 2.8988E-05 | -4.30558E-06 | 3.51605E-07 | -1.4377E-08 | 2.40421E-10 |
| 8 | 0.002680175 | -5.69554E-04 | 2.89697E-04 | -8.76799E-05 | 2.74724E-05 | -3.74389E-06 | 2.95377E-07 | -6.58311E-10 |
| 9 | 0 | 7.56394E-04 | 2.23497E-05 | 1.33687E-04 | -5.77752E-05 | 1.31005E-05 | -8.91004E-07 | 0 |
| 13 | 0 | 2.777755E-03 | 4.62935E-04 | -1.95141E-04 | 5.3647E-05 | 4.73992E-06 | -3.88954E-06 | 0 |
| 14 | 0 | 2.50829E-04 | -2.00042E-05 | -6.04321E-07 | 2.50371E-08 | 0 | 0 | 0 |
| 15 | 0 | -6.30892E-04 | -1.30592E-05 | -2.03079E-07 | 5.19281E-09 | 5.79898E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 9.73 | mm | 0.0389 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 21.04 | mm | 0.0842 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.03 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.03 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.03 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
