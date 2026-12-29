# Telephoto lens, 6 elements, 100 mm

- lens: US4206976A/table-2
- source: US4206976A
- example: Table 2, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Compact telephoto lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 9.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 9.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.372 | 6.667 | 1.62299 / 58.2 | element 1 |
| 2 | -1211.575 | 0.148 | air |  |
| 3 | 31.125 | 3.758 | 1.60311 / 60.7 | element 2 |
| 4 | 74.009 | 2.877 | air |  |
| 5 | -398.593 | 3.183 | 1.7618 / 27.1 | element 3 |
| 6 | -44.266 | 1.547 | 1.71736 / 29.5 | element 4 |
| 7 | 23.67 | 35.435 | air |  |
| 8 | -18.849 | 1.111 | 1.60311 / 60.7 | element 5 |
| 9 | -44.975 | 0.222 | air |  |
| 10 | 679.225 | 2.963 | 1.72342 / 38 | element 6 |
| 11 | -39.824 | 29.972187 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
