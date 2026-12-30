# Zoom lens, 8 elements, 3.12 to 8.96 mm, f/1.46 to 2.68

- lens: US9354431B2/table-1
- source: US9354431B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.12 to 8.96
- f_number: 1.46 to 2.68
- half_field_deg: 65.08 to 21.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CALIN TECHNOLOGY CO., LTD. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 3.12 to 8.96 mm at f/1.46 to 2.68, with a half field of 65.08
to 21.43 degrees. The table gives 2 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.12 | 1.46 | 65.075 | 10.85 | 7.62492 | 5.3 |
| 2 | 8.96 | 2.68 | 21.425 | 1.70997 | 0.757 | 12.16701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7127 | 0.87384 | 1.740999 / 52.6365 | element 1 |
| 2 | 7.0844 | 4.94307 | air |  |
| 3 | -34.6623 | 0.71 | 1.740999 / 52.6365 | element 2 |
| 4 | 9.6216 | 1.085 | air |  |
| 5 | 11.3517 | 2.48716 | 1.808095 / 22.7608 | element 3 |
| 6 | 44.6049 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 6.9504 | 3.98523 | 1.496999 / 81.54 | element 4, asphere |
| 9 | -14.9686 | 0.11 | air | asphere |
| 10 | 11.7008 | 1.75555 | 1.729157 / 54.68 | element 5 |
| 11 | 41.0622 | 0.71 | 1.84666 / 23.7779 | element 6 |
| 12 | 7.9522 | 1.08423 | air |  |
| 13 | 11.7204 | 1.91508 | 1.903664 / 31.3183 | element 7 |
| 14 | 7.6823 | 0.96566 | air |  |
| 15 | 10.0989 | 2.35275 | 1.66955 / 55.4 | element 8, asphere |
| 16 | -39.4596 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.64394E-04 | -3.00424E-06 | 1.53817E-07 | -9.74013E-09 |
| 9 | 0 | 4.59607E-04 | -2.83414E-06 | 1.39784E-07 | -7.99712E-09 |
| 15 | 0 | -4.95779E-05 | -3.54637E-05 | -1.30151E-06 | -1.54358E-07 |
| 16 | 0 | 1.67274E-04 | -2.40486E-05 | -2.41311E-06 | 1.35554E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.12 | mm | 0.0125 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
