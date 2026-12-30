# Camera lens, 7 elements, 3.87 mm

- lens: USRE49789E/table-19
- source: USRE49789E
- example: Table 19, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The focal length is 3.87 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.07455 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.677 | 0.7364 | 1.55 / 56.1 | element 1, conic |
| 2 | 5.6504 | 0.1491 | air | conic |
| 3 | 5.5717 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 3.589 | 0.208 | air | conic |
| 5 | 12.1907 | 0.4758 | 1.55 / 56.1 | element 3, conic |
| 6 | -9.406 | 0.06 | air | conic |
| 7 | -58.4894 | 0.2539 | 1.67 / 20.4 | element 4, conic |
| 8 | 12.4212 | 0.1608 | air | conic |
| 9 | -12.7628 | 0.2891 | 1.67 / 20.4 | element 5, conic |
| 10 | -16.5685 | 0.1617 | air | conic |
| 11 | 9.3158 | 0.4868 | 1.55 / 56.1 | element 6, conic |
| 12 | -1.7122 | 0.3004 | air | conic |
| 13 | -2.9542 | 0.3262 | 1.54 / 55.7 | element 7, conic |
| 14 | 1.6722 | 0.3045 | air | conic |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.5573 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.0566 |
| 2 | -0.96 |
| 3 | -12.2918 |
| 4 | -5.6149 |
| 5 | 74.497 |
| 6 | 47.6557 |
| 7 | 98 |
| 8 | 50.3574 |
| 9 | 91.9118 |
| 10 | -45.7911 |
| 11 | 34.4018 |
| 12 | -10.047 |
| 13 | -2.4352 |
| 14 | -15.7187 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
