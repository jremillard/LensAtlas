# Camera lens, 9 elements, 1 mm

- lens: US5949589A/table-4
- source: US5949589A
- example: Table 4, in text.md
- type: camera lens
- elements: 9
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

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus type lens". It has 9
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
| 1 | 1.706 | 0.307 | 1.713 / 53.9 | element 1 |
| 2 | 5.132 | 0.005 | air |  |
| 3 | 1.179 | 0.148 | 1.834 / 37.3 | element 2 |
| 4 | 0.641 | 0.269 | air |  |
| 5 | 6.669 | 0.102 | 1.834 / 37.3 | element 3 |
| 6 | 0.639 | 0.422 | air |  |
| 7 | 4.174 | 0.268 | 1.8061 / 33.3 | element 4 |
| 8 | -1.89 | 0.322 | air |  |
| 9 | -1.126 | 0.161 | 1.48749 / 70.4 | element 5 |
| 10 | -0.77 | 1.269 | air |  |
| 11 | -5.377 | 0.309 | 1.48749 / 70.4 | element 6 |
| 12 | -0.724 | 0.121 | 1.84666 / 23.8 | element 7 |
| 13 | -1.642 | 0.008 | air |  |
| 14 | 171.607 | 0.211 | 1.48749 / 70.4 | element 8 |
| 15 | -1.82 | 0.008 | air |  |
| 16 | 4.19 | 0.193 | 1.7725 / 49.6 | element 9 |
| 17 | -5.518 | 0.684 | air |  |
| 18 | infinity | 1.345 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.000994 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
