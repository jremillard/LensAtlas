# Camera lens, 6 elements, 4.44 mm

- lens: US9195029B2/table-14
- source: US9195029B2
- example: Table 14, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 4.44 mm.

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
| 2 | 2.9748 | 0.641 | 1.547 / 56.1 | element 1 |
| 3 | -6.5505 | 0.122 | air |  |
| 4 | -8.9024 | 0.407 | 1.547 / 56.1 | element 2 |
| 5 | -2.7695 | 0.1 | air |  |
| 6 | -2.7861 | 0.406 | 1.62 / 25.6 | element 3 |
| 7 | -123.3492 | 0.662 | air |  |
| 8 | -1.7683 | 0.678 | 1.547 / 56.1 | element 4 |
| 9 | -1.6417 | 0.1 | air |  |
| 10 | 4.085 | 0.458 | 1.547 / 56.1 | element 5 |
| 11 | 3.2046 | 0.26 | air |  |
| 12 | 1.7027 | 0.682 | 1.547 / 56.1 | element 6 |
| 13 | 1.3148 | 0.403 | air |  |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.754 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43963 | mm | 0.0178 | printed | lens table of Table 14 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.45486 | mm | 0.006 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
