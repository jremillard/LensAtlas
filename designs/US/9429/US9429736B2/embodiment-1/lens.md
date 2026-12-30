# Camera lens, 6 elements, 4.09 mm

- lens: US9429736B2/embodiment-1
- source: US9429736B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 4.09 mm.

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
| 1 | 1.526 | 0.368 | 1.546 / 56.1 | element 1 |
| 2 | 40.7516 | 0.103 | air |  |
| 3 | 3.304 | 0.265 | 1.639 / 23.4 | element 2 |
| 4 | 1.6417 | 0.346 | air |  |
| 5 | 60.4625 | 0.396 | 1.546 / 56.1 | element 3 |
| 6 | 28.6383 | 0.28 | air |  |
| 7 | -11.4963 | 0.452 | 1.546 / 56.1 | element 4 |
| 8 | -1.8821 | 0.2 | air |  |
| 9 | -1.0947 | 0.366 | 1.641 / 24 | element 5 |
| 10 | -1.4527 | 0.389 | air |  |
| 11 | 3.6227 | 0.867 | 1.546 / 56.1 | element 6 |
| 12 | 1.5733 | 0.261 | air |  |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
