# Camera lens, 6 elements, 4.08 mm

- lens: US9429736B2/embodiment-2
- source: US9429736B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 4.08 mm.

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
| 1 | 1.5579 | 0.524 | 1.546 / 56.1 | element 1 |
| 2 | 52.8207 | 0.1 | air |  |
| 3 | 4.1293 | 0.265 | 1.639 / 23.4 | element 2 |
| 4 | 1.8117 | 0.328 | air |  |
| 5 | 31.2499 | 0.468 | 1.546 / 56.1 | element 3 |
| 6 | 19.7761 | 0.152 | air |  |
| 7 | -18.8115 | 0.468 | 1.546 / 56.1 | element 4 |
| 8 | -1.8607 | 0.2 | air |  |
| 9 | -1.1485 | 0.374 | 1.641 / 24 | element 5 |
| 10 | -1.4518 | 0.379 | air |  |
| 11 | 5.3377 | 0.81 | 1.546 / 56.1 | element 6 |
| 12 | 1.5809 | 0.23 | air |  |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.3972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
