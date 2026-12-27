# Camera lens, 6 elements, 5.183 mm

- lens: US9195029B2/table-30
- source: US9195029B2
- example: Table 30, TABLE-US-00030 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.183
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 5.183 mm.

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
| 1 | infinity | 0.03 | air |  |
| 2 | 2.8129 | 0.582 | 1.547 / 56.1 | element 1 |
| 3 | -100 | 0.112 | air |  |
| 4 | 9.0359 | 0.526 | 1.547 / 56.1 | element 2 |
| 5 | -3.8048 | 0.1 | air |  |
| 6 | -4.5721 | 0.736 | 1.62 / 25.6 | element 3 |
| 7 | 6.8279 | 0.518 | air |  |
| 8 | -1.9263 | 0.777 | 1.547 / 56.1 | element 4 |
| 9 | -1.5686 | 0.119 | air |  |
| 10 | -1.9306 | 0.52 | 1.547 / 56.1 | element 5 |
| 11 | -2.7908 | 0.395 | air |  |
| 12 | 2.1374 | 0.8 | 1.547 / 56.1 | element 6 |
| 13 | 1.4874 | 0.556 | air |  |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18292 | mm | 0.0207 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
