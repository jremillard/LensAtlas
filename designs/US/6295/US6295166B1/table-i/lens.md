# Projection lens, 5 elements, 1 mm

- lens: US6295166B1/table-i
- source: US6295166B1
- example: Table I, in text.md
- type: projection lens
- elements: 5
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

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens for projection
type of television system". It has 5 elements with spherical surfaces only. The focal length is 1
mm.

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
| 1 | 0.3593 | 0.0975 | 1.6301 / 60 | element 1 |
| 2 | 2.5567 | 0.0232 | air |  |
| 3 | 0.8185 | 0.0668 | 1.6304 / 59.9 | element 2 |
| 4 | 1.2028 | 0.1566 | air |  |
| 5 | -0.3651 | 0.0228 | 1.8 / 25 | element 3 |
| 6 | 0.4288 | 0.0884 | air |  |
| 7 | -0.884 | 0.1089 | 1.6588 / 51.4 | element 4 |
| 8 | -0.3967 | 0.0958 | air |  |
| 9 | 0.5886 | 0.1262 | 1.7018 / 41.4 | element 5 |
| 10 | -4.4722 | 0.0532 | air |  |
| 11 | infinity | 0.3503 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.145468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
