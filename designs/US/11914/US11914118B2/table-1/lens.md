# Camera lens, 7 elements, 11.4 mm

- lens: US11914118B2/table-1
- source: US11914118B2
- example: Table 1, in text.md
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
| 4 | -46.4043 | 0.7 | 1.544 / 56 | element 1, conic |
| 5 | 9.0421 | 0.22 | air | conic |
| 6 | 8.84 | 0.95 | 1.651 / 21.5 | element 2, conic |
| 7 | 12.8335 | 8.8484 | air | conic |
| 8 | 5.4399 | 1.6499 | 1.497 / 81.5 | element 3, conic |
| 9 | -24.9406 | 1.4756 | air | conic |
| 10 | 108.7313 | 1.1948 | 1.544 / 56 | element 4, conic |
| 11 | -7.9452 | 0.083 | air | conic |
| 12 | -8.4642 | 1.35 | 1.635 / 23.9 | element 5, conic |
| 13 | -99.798 | 3.7985 | air | conic |
| 14 | -9.4446 | 2.05 | 1.651 / 21.5 | element 6, conic |
| 15 | -6.067 | 0.4643 | air | conic |
| 16 | -8.4886 | 1.1654 | 1.544 / 56 | element 7, conic |
| 17 | 11.5897 | 2.9447 | air | conic |
| 18 | infinity | 0.11 | 1.516 / 64.1 |  |
| 19 | infinity | 0.5927 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -5.5366504 |
| 5 | -1.7497077 |
| 6 | -0.77356599 |
| 7 | -0.77090525 |
| 8 | -1.0723638 |
| 9 | -73.164313 |
| 10 | 98 |
| 11 | -5.5366504 |
| 12 | -7.3081625 |
| 13 | -100 |
| 14 | -25.032713 |
| 15 | -14.171581 |
| 16 | -75.023982 |
| 17 | -9.669208 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
