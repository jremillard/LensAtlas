# Camera lens, 6 elements, 4.4 mm, f/1.8

- lens: US9632215B2/table-9
- source: US9632215B2
- example: Table 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has 6
elements with spherical surfaces only. The focal length is 4.4 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.877446 | 0.1694916 | air | 2 in the patent, conic |
| 2 | 2.215542 | 0.7797962 | 1.5441 / 56.092784 | 3 in the patent, element 1, conic |
| 3 | -5.170679 | 0.06 | air | 4 in the patent, conic |
| 4 | 67.433425 | 0.4654258 | 1.632 / 23.407407 | 5 in the patent, element 2, conic |
| 5 | 3.184439 | 0.5111926 | air | 6 in the patent, conic |
| 6 | -3.740586 | 0.302775 | 1.5441 / 56.092784 | 7 in the patent, element 3, conic |
| 7 | -3.562462 | 0.06 | air | 8 in the patent, conic |
| 8 | 1197.4801 | 1.4681611 | 1.5441 / 56.092784 | 9 in the patent, element 4, conic |
| 9 | -1.76099 | 0.1504279 | air | 10 in the patent, conic |
| 10 | 4.5897101 | 0.4257628 | 1.5441 / 56.092784 | 11 in the patent, element 5, conic |
| 11 | 1.0176819 | 0.3859835 | air | 12 in the patent, conic |
| 12 | infinity | 0.21 | 1.516798 / 64.1983 | 13 in the patent, element 6 |
| 13 | infinity | 0.5992088 | air | 14 in the patent |
| 14 | infinity | 0.0007647 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 2.8637138 |
| 2 | -1.581197 |
| 3 | -2.005219055 |
| 4 | 1.1174162 |
| 5 | 3.8991602 |
| 6 | -4.653247 |
| 7 | -13.43453 |
| 8 | -3 |
| 9 | -0.416597 |
| 10 | -1 |
| 11 | -3.820054 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
