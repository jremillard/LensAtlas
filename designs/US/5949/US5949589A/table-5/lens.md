# Camera lens, 10 elements, 1 mm

- lens: US5949589A/table-5
- source: US5949589A
- example: Table 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus type lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.234 | 0.176 | 1.84666 / 23.8 | element 1 |
| 2 | 1.592 | 0.079 | air |  |
| 3 | 1.808 | 0.367 | 1.835 / 43 | element 2 |
| 4 | 6.305 | 0.008 | air |  |
| 5 | 1.32 | 0.122 | 1.835 / 43 | element 3 |
| 6 | 0.668 | 0.333 | air |  |
| 7 | 3.886 | 0.103 | 1.835 / 43 | element 4 |
| 8 | 0.832 | 0.378 | air |  |
| 9 | 8.824 | 0.232 | 1.84666 / 23.8 | element 5 |
| 10 | -3.208 | 0.381 | air |  |
| 11 | -5.677 | 0.594 | 1.5168 / 64.2 | element 6 |
| 12 | -1.046 | 1.282 | air |  |
| 13 | -2.233 | 0.35 | 1.60311 / 60.7 | element 7 |
| 14 | -0.666 | 0.122 | 1.84666 / 23.8 | element 8 |
| 15 | -1.772 | 0.209 | air |  |
| 16 | -2.895 | 0.202 | 1.7725 / 49.6 | element 9 |
| 17 | -1.828 | 0.008 | air |  |
| 18 | 3.577 | 0.303 | 1.8042 / 46.5 | element 10 |
| 19 | -4.591 | 0.718 | air |  |
| 20 | infinity | 1.345 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.002747 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
