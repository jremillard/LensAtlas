# Camera lens, 6 elements, 4.57 mm

- lens: US11635588B2/table-11
- source: US11635588B2
- example: Table 11, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements with spherical surfaces only. The focal length is 4.57 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5752 | air | 0 in the patent, stop |
| 2 | 1.6072 | 0.8137 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 5.1741 | 0.1278 | air | 2 in the patent |
| 4 | 21.4708 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 6.9184 | 0.2608 | air | 4 in the patent, conic |
| 6 | -333.3333 | 0.3211 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -33.118 | 0.1291 | air | 6 in the patent, conic |
| 8 | 173.2063 | 0.2673 | 1.65 / 23.5 | 7 in the patent, element 4 |
| 9 | 500 | 0.5167 | air | 8 in the patent |
| 10 | 16.4179 | 0.6506 | 1.67 / 20.4 | 9 in the patent, element 5, conic |
| 11 | 31.0357 | 0.1544 | air | 10 in the patent, conic |
| 12 | 3.5375 | 0.7724 | 1.64 / 55.7 | 11 in the patent, element 6, conic |
| 13 | 1.8103 | 0.4169 | air | 12 in the patent, conic |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4118 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.0079 |
| 4 | 30.2176 |
| 5 | 2.7171 |
| 6 | -99 |
| 7 | 99 |
| 10 | -72.7749 |
| 11 | 81.4766 |
| 12 | -0.6844 |
| 13 | -1.0013 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
