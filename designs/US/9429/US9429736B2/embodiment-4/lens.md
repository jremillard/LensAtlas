# Camera lens, 6 elements, 4.07 mm

- lens: US9429736B2/embodiment-4
- source: US9429736B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 4.07 mm.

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
| 1 | 1.5876 | 0.546 | 1.546 / 56.1 | element 1 |
| 2 | 28.2697 | 0.1 | air |  |
| 3 | 3.2326 | 0.282 | 1.639 / 23.4 | element 2 |
| 4 | 1.6274 | 0.305 | air |  |
| 5 | 7.0777 | 0.28 | 1.546 / 56.1 | element 3 |
| 6 | 4.5532 | 0.12 | air |  |
| 7 | 12.4861 | 0.463 | 1.546 / 56.1 | element 4 |
| 8 | -3.8661 | 0.32 | air |  |
| 9 | -1.1565 | 0.36 | 1.641 / 24 | element 5 |
| 10 | -1.483 | 0.102 | air |  |
| 11 | 2.4612 | 1.029 | 1.546 / 56.1 | element 6 |
| 12 | 1.7573 | 0.223 | air |  |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.573 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
