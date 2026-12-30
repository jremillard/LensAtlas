# Camera lens, 7 elements, 11.4 mm

- lens: US11914118B2/table-3
- source: US11914118B2
- example: Table 3, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements with spherical surfaces only. The focal length is 11.4 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.717 / 29.5 |  |
| 2 | infinity | 2.5 | 1.717 / 29.5 |  |
| 3 | infinity | 1.8 | air |  |
| 4 | -37.7569 | 0.7 | 1.544 / 56 | element 1, conic |
| 5 | 9.3967 | 0.058 | air | conic |
| 6 | 8.844 | 0.95 | 1.651 / 21.5 | element 2, conic |
| 7 | 13.0325 | 8.855 | air | conic |
| 8 | 5.4635 | 1.85 | 1.497 / 81.5 | element 3, conic |
| 9 | -25.4456 | 1.3504 | air | conic |
| 10 | 88.6058 | 1.2376 | 1.544 / 56 | element 4, conic |
| 11 | -7.8311 | 0.0977 | air | conic |
| 12 | -7.9656 | 1.35 | 1.635 / 23.9 | element 5, conic |
| 13 | -56.4491 | 3.7915 | air | conic |
| 14 | -9.1411 | 2.05 | 1.651 / 21.5 | element 6, conic |
| 15 | -5.9525 | 0.4597 | air | conic |
| 16 | -8.4819 | 1.1572 | 1.544 / 56 | element 7, conic |
| 17 | 11.7052 | 2.9389 | air | conic |
| 18 | infinity | 0.11 | 1.516 / 64.1 |  |
| 19 | infinity | 0.5944 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -5.7292087 |
| 5 | -1.6616868 |
| 6 | -0.75094217 |
| 7 | -0.61940917 |
| 8 | -1.0703386 |
| 9 | -73.936829 |
| 10 | 20.7557777 |
| 11 | -5.7292087 |
| 12 | -7.2234119 |
| 13 | -93.999017 |
| 14 | -24.45726 |
| 15 | -14.039021 |
| 16 | -74.31389 |
| 17 | -10.2589979 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
