# Zoom projection lens, 13 elements, 0.995 mm

- lens: US6768595B2/table-1
- source: US6768595B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.995
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Five-group zoom lens and
projection display device including it". It has 13 elements with spherical surfaces only. The focal
length is 0.995 mm.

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
| 1 | 6.663 | 0.118 | 1.7725 / 49.6 | element 1 |
| 2 | -5.514 | 0.006 | air |  |
| 3 | 2.734 | 0.041 | 1.48749 / 70.2 | element 2 |
| 4 | 0.688 | 0.305 | air |  |
| 5 | -0.953 | 0.04 | 1.64769 / 33.8 | element 3 |
| 6 | 7.212 | 0.208 | air |  |
| 7 | -3.6 | 0.121 | 1.8061 / 40.9 | element 4 |
| 8 | -1.171 | 0.006 | air |  |
| 9 | 1.094 | 0.153 | 1.83481 / 42.7 | element 5 |
| 10 | -11.515 | 0.239 | air |  |
| 11 | -2.208 | 0.037 | 1.48749 / 70.2 | element 6 |
| 12 | 1.075 | 0.303 | air |  |
| 13 | 1.005 | 0.026 | 1.834 / 37.2 | element 7 |
| 14 | 0.607 | 0.173 | 1.62041 / 60.3 | element 8 |
| 15 | -2.285 | 0.082 | air |  |
| 16 | 1.536 | 0.026 | 1.84666 / 23.8 | element 9 |
| 17 | 0.855 | 0.245 | air |  |
| 18 | -0.584 | 0.034 | 1.84666 / 23.8 | element 10 |
| 19 | 3.613 | 0.242 | 1.603 / 65.4 | element 11 |
| 20 | -0.801 | 0.006 | air |  |
| 21 | 22.216 | 0.186 | 1.83481 / 42.7 | element 12 |
| 22 | -1.36 | 0.006 | air |  |
| 23 | 2.345 | 0.146 | 1.84666 / 23.8 | element 13 |
| 24 | -10.579 | 0.415 | air |  |
| 25 | infinity | 0.901 | 1.5168 / 64.2 |  |
| 26 | infinity | -0.013639 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9954 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 12, 15, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
