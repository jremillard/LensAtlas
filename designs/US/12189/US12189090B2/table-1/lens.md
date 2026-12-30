# Camera lens, 9 elements, 4.84 mm

- lens: US12189090B2/table-1
- source: US12189090B2
- example: Table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: not given
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly". It
has 9 elements with spherical surfaces only. The focal length is 4.84 mm, with a half field of 43
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3838 | air | 0 in the patent, stop |
| 2 | 2.2029 | 0.4861 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 3.2517 | 0.1406 | air | 2 in the patent, conic |
| 4 | 4.2034 | 0.2617 | 1.55 / 56.1 | 3 in the patent, element 2, conic |
| 5 | 14.7512 | 0.0347 | air | 4 in the patent, conic |
| 6 | 4.2907 | 0.22 | 1.67 / 20.4 | 5 in the patent, element 3, conic |
| 7 | 3.1241 | 0.3444 | air | 6 in the patent, conic |
| 8 | -14.2465 | 0.3507 | 1.55 / 56.1 | 7 in the patent, element 4, conic |
| 9 | -5.4461 | 0.041 | air | 8 in the patent, conic |
| 10 | -10.5006 | 0.25 | 1.67 / 20.4 | 9 in the patent, element 5, conic |
| 11 | 16.0605 | 0.0813 | air | 10 in the patent, conic |
| 12 | -47.9656 | 0.8367 | 1.57 / 38 | 11 in the patent, element 6, conic |
| 13 | -13.3946 | 0.2137 | air | 12 in the patent, conic |
| 14 | 2.7986 | 0.6117 | 1.54 / 55.9 | 13 in the patent, element 7, conic |
| 15 | -6.0217 | 0.6898 | air | 14 in the patent, conic |
| 16 | -2.7778 | 0.4 | 1.64 / 23.8 | 15 in the patent, element 8, conic |
| 17 | -3.6393 | 0.1191 | air | 16 in the patent, conic |
| 18 | -3.6386 | 0.6839 | 1.54 / 55.9 | 17 in the patent, element 9, conic |
| 19 | 3.9239 | 0.3219 | air | 18 in the patent, conic |
| 20 | infinity | 0.21 | 1.52 / 64.2 | 19 in the patent |
| 21 | infinity | 0.2031 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.1597 |
| 3 | -0.232 |
| 4 | -2.3575 |
| 5 | -13.9199 |
| 6 | -3.1995 |
| 7 | -1.3457 |
| 8 | 96.1057 |
| 9 | 2.2851 |
| 10 | 17.055 |
| 11 | -30.8791 |
| 12 | -99 |
| 13 | 27.9606 |
| 14 | -5.7546 |
| 15 | -26.3703 |
| 16 | -0.9773 |
| 17 | -1.1542 |
| 18 | -1.0335 |
| 19 | -1.6868 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.2 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.679 mm and the patent prints 4.84. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
