# Camera lens, 5 elements, 5.148 mm

- lens: US7639433B1/table-1
- source: US7639433B1
- example: Table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.148
- f_number: not given
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Young Optics Inc. from the patent "Fixed-focus lens". It has 5 elements with
spherical surfaces only. The focal length is 5.148 mm, with a half field of 28.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.7 / 55.53 | element 1 |
| 2 | 5.015 | 5.73 | air |  |
| 3 | 13.001 | 2.5 | 1.81 / 25.43 | element 2 |
| 4 | -36.655 | 2.95 | air |  |
| 5 | -19.873 | 1.63 | 1.85 / 23.78 | element 3 |
| 6 | 5.626 | 3.26 | 1.68 / 55.34 | element 4 |
| 7 | -8.756 | 0.15 | air |  |
| 8 | infinity | 0.31 | air | stop |
| 9 | 9.582 | 1.88 | 1.71 / 53.87 | element 5 |
| 10 | infinity | 1.5 | air |  |
| 11 | infinity | 3.05 | 1.52 / 64.17 |  |
| 12 | infinity | 5.13 | air |  |
| 13 | infinity | 0.65 | 1.52 / 64.17 |  |
| 14 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.148 | mm | 0.0206 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful value** `f` (calculated 5.11412). The indexes are printed with two decimals. That
  explains the difference between the printed focal length of 5.148 mm and the calculated 5.114 mm.
