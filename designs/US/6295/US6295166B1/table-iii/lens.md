# Projection lens, 5 elements, 1 mm

- lens: US6295166B1/table-iii
- source: US6295166B1
- example: Table III, in text.md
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
| 1 | 0.2944 | 0.0925 | 1.6204 / 60.4 | element 1 |
| 2 | 0.5476 | 0.1559 | air |  |
| 3 | 0.3868 | 0.0817 | 1.6204 / 60.4 | element 2 |
| 4 | 27.4476 | 0.0591 | air |  |
| 5 | -0.2803 | 0.0201 | 1.8052 / 25.5 | element 3 |
| 6 | 0.4195 | 0.1614 | air |  |
| 7 | -0.9157 | 0.1038 | 1.67 / 47.2 | element 4 |
| 8 | -0.5622 | 0.0023 | air |  |
| 9 | 0.9271 | 0.0722 | 1.7015 / 41.4 | element 5 |
| 10 | -0.7941 | 0.054 | air |  |
| 11 | infinity | 0.3557 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.148058 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
