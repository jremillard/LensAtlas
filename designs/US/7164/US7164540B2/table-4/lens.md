# Zoom lens, 9 elements, 28.50 to 138.00 mm, f/4.8 to 12

- lens: US7164540B2/table-4
- source: US7164540B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.50 to 138.00
- f_number: 4.8 to 12
- half_field_deg: 37.1 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 28.50 to 138.00 mm at f/4.8 to 12, with a half field of 37.1
to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.50 | 4.8 | 37.1 | 1.8 | 3.1 | 11.63 | 8.00428 |
| 2 | 70.00 | 7.7 | 17.2 | 9.02 | 2.8 | 3.57 | 38.921641 |
| 3 | 138.00 | 12 | 8.8 | 14.7 | 0.3 | 3.48 | 64.943667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.382 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -51.19 | 0.1 | air |  |
| 3 | 34 | 3 | 1.60311 / 60.7 | element 2 |
| 4 | -50.661 | d4 | air |  |
| 5 | -16.815 | 1 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 10.426 | 2.86 | 1.80518 / 25.4 | element 4 |
| 7 | 28.589 | d7 | air |  |
| 8 | 10.888 | 1 | 1.80518 / 25.4 | element 5 |
| 9 | 7.502 | 3.7 | 1.58913 / 61.2 | element 6 |
| 10 | -108.815 | 0.2 | air | asphere |
| 11 | 43.46 | 2.4 | 1.51633 / 64.1 | element 7 |
| 12 | -21.272 | d12 | air |  |
| 13 | -113.135 | 2.8 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -23.031 | 3.16 | air | asphere |
| 15 | -9.678 | 1.3 | 1.72916 / 54.7 | element 9 |
| 16 | 768.406 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.322e-05 | 3.9879e-07 | -3.5918e-09 |
| 10 | 0 | 0.00016388 | 1.0725e-06 | -1.0973e-08 |
| 13 | 0 | 5.742e-05 | 6.1735e-07 | 1.0702e-08 |
| 14 | 0 | -4.6592e-05 | 1.0334e-06 | 6.0275e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.50 | mm | 0.114 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 70.00 | mm | 0.28 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 138.00 | mm | 0.552 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
