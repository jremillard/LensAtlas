# Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3

- lens: US6580565B2/table-1
- source: US6580565B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 28.76
- f_number: 2.4 to 4.3
- half_field_deg: 31.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 10 elements and one
aspheric surface. The focal length is 8.1 to 28.76 mm at f/2.4 to 4.3, with a half field of 31.9 to
9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.4 | 31.9 | 1.2 | 19.33 | 4.88 | 2.405643 |
| 2 | 17.5 | 3.3 | 15 | 6.34 | 8.54 | 11.5 | 2.405954 |
| 3 | 28.76 | 4.3 | 9.3 | 7.66 | 3.25 | 20.09 | 2.389466 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.982 | 4.57 | 1.48749 / 70.2 | element 1 |
| 2 | -334.408 | d2 | air |  |
| 3 | 49.23 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 9.266 | 2.88 | air |  |
| 5 | -15.85 | 1 | 1.816 / 46.6 | element 3 |
| 6 | 23.775 | 3.16 | air |  |
| 7 | 36.32 | 2.07 | 1.80518 / 25.4 | element 4 |
| 8 | -36.32 | d8 | air |  |
| 9 | 10.28 | 2.45 | 1.60311 / 60.7 | element 5 |
| 10 | -367.965 | 0.21 | air |  |
| 11 | 9.035 | 2.6 | 1.58913 / 61.2 | element 6 |
| 12 | -203.34 | 1.28 | 1.80518 / 25.4 | element 7 |
| 13 | 9.718 | 1.72 | air |  |
| 14 | 11.848 | 2.1 | 1.58913 / 61.2 | element 8, asphere |
| 15 | -80 | 0.9 | 1.6223 / 53.2 | element 9 |
| 16 | 8.072 | d16 | air |  |
| 17 | 15.06 | 2.95 | 1.48749 / 70.2 | element 10 |
| 18 | -34.119 | 1.5 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -6.4312E-04 | -1.1783E-05 | -1.638E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 17.5 | mm | 0.07 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 28.76 | mm | 0.115 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
