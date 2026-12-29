# Camera lens, 10 elements, 1 mm

- lens: US5949589A/table-1
- source: US5949589A
- example: Table 1, in text.md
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
| 1 | 2.233 | 0.327 | 1.7725 / 49.6 | element 1 |
| 2 | 5.706 | 0.008 | air |  |
| 3 | 1.522 | 0.174 | 1.834 / 37.3 | element 2 |
| 4 | 0.958 | 0.181 | air |  |
| 5 | 1.678 | 0.121 | 1.834 / 37.3 | element 3 |
| 6 | 0.72 | 0.226 | air |  |
| 7 | 3.029 | 0.102 | 1.835 / 43 | element 4 |
| 8 | 0.923 | 0.308 | air |  |
| 9 | 3.748 | 0.341 | 1.69895 / 30.1 | element 5 |
| 10 | -2.877 | 0.391 | air |  |
| 11 | -6.458 | 0.537 | 1.5168 / 64.2 | element 6 |
| 12 | -1.096 | 1.458 | air |  |
| 13 | -2.238 | 0.333 | 1.5168 / 64.2 | element 7 |
| 14 | -0.736 | 0.121 | 1.84666 / 23.8 | element 8 |
| 15 | -1.661 | 0.063 | air |  |
| 16 | -22.733 | 0.294 | 1.58913 / 61.3 | element 9 |
| 17 | -1.724 | 0.008 | air |  |
| 18 | 2.785 | 0.26 | 1.72 / 50.3 | element 10 |
| 19 | 982.874 | 0.712 | air |  |
| 20 | infinity | 1.345 | 1.5168 / 64.2 |  |
| 21 | infinity | -0.001187 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
