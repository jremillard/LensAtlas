# Camera lens, 10 elements, 248 mm, f/8

- lens: US3728010A/lens-table-1
- source: US3728010A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 248
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Co., Ltd. from the patent "VARIABLE-MAGNIFYING-POWER SYMMETRICAL LENS
SYSTEM". It has 10 elements with spherical surfaces only. The focal length is 248 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.65 | 6.58 | 1.53996 / 59.7 | element 1 |
| 2 | 101.29 | 4.8 | air |  |
| 3 | 96.68 | 3.29 | 1.53172 / 48.9 | element 2 |
| 4 | 64.89 | 1.48 | air |  |
| 5 | 56.4 | 12.77 | 1.6779 / 55.5 | element 3 |
| 6 | -150.04 | 2.38 | 1.62374 / 47 | element 4 |
| 7 | 44.58 | 4.19 | air |  |
| 8 | 59.5 | 10.43 | 1.589 / 48.6 | element 5 |
| 9 | 95.76 | 8.43 | air |  |
| 10 | -95.76 | 10.43 | 1.589 / 48.6 | element 6 |
| 11 | -59.5 | 4.19 | air |  |
| 12 | -44.58 | 2.38 | 1.62374 / 47 | element 7 |
| 13 | 150.04 | 12.77 | 1.6779 / 55.5 | element 8 |
| 14 | -56.4 | 1.48 | air |  |
| 15 | -64.89 | 3.29 | 1.53172 / 48.9 | element 9 |
| 16 | -96.68 | 4.8 | air |  |
| 17 | -101.29 | 6.58 | 1.53996 / 59.7 | element 10 |
| 18 | -78.65 | 201.749838 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 248 | mm | 0.992 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
