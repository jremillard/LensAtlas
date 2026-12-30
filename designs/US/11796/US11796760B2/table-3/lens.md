# Camera lens, 5 elements

- lens: US11796760B2/table-3
- source: US11796760B2
- example: Table 3, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 19.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | air |  |
| 2 | infinity | 6 | 1.723 / 29.5 |  |
| 3 | infinity | 4 | 1.723 / 29.5 |  |
| 4 | infinity | 2.35 | air |  |
| 5 | 4.96 | 2.341 | 1.534 / 55.7 | element 1, asphere |
| 6 | -15.58 | 0.1 | air | asphere |
| 7 | -94.88 | 0.888 | 1.639 / 23.5 | element 2, asphere |
| 8 | 4.14 | 1.242 | air | asphere |
| 9 | 3.95 | 0.961 | 1.671 / 19.2 | element 3, asphere |
| 10 | 33.13 | 0.1 | air | asphere |
| 11 | 13.7 | 0.5 | 1.639 / 23.5 | element 4, asphere |
| 12 | 3.01 | 1.228 | air | asphere |
| 13 | 6.25 | 0.899 | 1.544 / 56.1 | element 5, asphere |
| 14 | 10.61 | 8.353 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 1.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.65434 | 3E-04 | 0 | 0 | 0 | 0 |
| 6 | -1.10165 | 7.1E-04 | -2E-05 | 0 | 0 | 0 |
| 7 | -99 | -1.44E-03 | 1.2E-04 | 0 | 0 | 0 |
| 8 | 0.04811 | -3.32E-03 | 1E-05 | -1E-05 | 0 | 0 |
| 9 | 0.03444 | -2.86E-03 | 1.9E-04 | -1E-05 | 0 | 0 |
| 10 | 71.93392 | -2.88E-03 | 3.2E-04 | -2E-05 | 0 | 0 |
| 11 | -0.24152 | -2.77E-03 | -6E-05 | 4E-05 | -1E-05 | 0 |
| 12 | -0.0475 | -5.58E-03 | 3.4E-04 | 1E-04 | 2E-05 | -1E-05 |
| 13 | -1.13402 | -5.56E-03 | 3E-04 | 9E-05 | 1E-05 | 0 |
| 14 | -7.13739 | -3.58E-03 | -1E-05 | 4E-05 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.174 | mm | 0.38 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 19.1 mm follows from the table.
