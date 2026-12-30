# Camera lens, 4 elements, 6.73 mm

- lens: US12838443B2/table-1
- source: US12838443B2
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Goertek Optical Technology Co., Ltd. from the patent "Optical imaging module and AR
device". It has 4 elements with spherical surfaces only. The focal length is 6.73 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.6 | 0.526 | 1.91 / 35.3 | element 1 |
| 2 | -19.798 | 0.1 | air |  |
| 3 | 3.556 | 1.733 | 1.91 / 35.3 | element 2 |
| 4 | 4.69 | 0.633 | air |  |
| 5 | 35.475 | 0.574 | 1.71 / 35.9 | element 3 |
| 6 | 2.297 | 1.871 | air |  |
| 7 | 4.992 | 1.137 | 1.9 / 31.3 | element 4 |
| 8 | -12.645 | 2.11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.73 | mm | 0.11 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.808 mm and the patent prints 6.73. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
