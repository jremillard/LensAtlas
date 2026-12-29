# Camera lens, 7 elements, 1 mm

- lens: US6549344B2/table-1
- source: US6549344B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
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

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro focus type wide-angle lens
apparatus using the same". It has 7 elements with spherical surfaces only. The focal length is 1 mm.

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
| 1 | 4.01 | 0.24 | 1.7725 / 49.6 | element 1 |
| 2 | 2.053 | 0.49 | air |  |
| 3 | 3.413 | 0.7 | 1.80517 / 25.4 | element 2 |
| 4 | -31.731 | 0.03 | air |  |
| 5 | 2.289 | 0.16 | 1.7725 / 49.6 | element 3 |
| 6 | 0.891 | 0.91 | air |  |
| 7 | infinity | 0.52 | air |  |
| 8 | -2.478 | 0.89 | 1.71299 / 53.8 | element 4 |
| 9 | -1.882 | 0.31 | air |  |
| 10 | infinity | 0.72 | air |  |
| 11 | 47.662 | 0.21 | 1.80517 / 25.4 | element 5 |
| 12 | 1.633 | 0.94 | 1.71299 / 53.8 | element 6 |
| 13 | -3.235 | 0.03 | air |  |
| 14 | 2.518 | 0.62 | 1.7725 / 49.6 | element 7 |
| 15 | -101.693 | 0 | air |  |
| 16 | infinity | 0.81 | 1.51632 / 64 |  |
| 17 | infinity | 1.32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
