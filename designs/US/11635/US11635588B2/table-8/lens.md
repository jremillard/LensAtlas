# Camera lens, 6 elements, 4.52 mm

- lens: US11635588B2/table-8
- source: US11635588B2
- example: Table 8, in text.md
- type: camera lens
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements with spherical surfaces only. The focal length is 4.52 mm.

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
| 1 | infinity | -0.5767 | air | 0 in the patent, stop |
| 2 | 1.608 | 0.8165 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 5.1954 | 0.1291 | air | 2 in the patent, conic |
| 4 | 25.5033 | 0.2573 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 7.4632 | 0.2554 | air | 4 in the patent, conic |
| 6 | 200 | 0.3167 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -34.6368 | 0.1381 | air | 6 in the patent, conic |
| 8 | -88.9217 | 0.2566 | 1.65 / 23.5 | 7 in the patent, element 4, conic |
| 9 | 2000 | 0.4795 | air | 8 in the patent, conic |
| 10 | 11.7846 | 0.6686 | 1.67 / 20.4 | 9 in the patent, element 5, conic |
| 11 | 22.2771 | 0.1652 | air | 10 in the patent, conic |
| 12 | 3.4832 | 0.7439 | 1.64 / 55.7 | 11 in the patent, element 6, conic |
| 13 | 1.8002 | 0.2676 | air | 12 in the patent, conic |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5611 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.0033 |
| 3 | -0.1324 |
| 4 | 99 |
| 5 | 1.123 |
| 6 | 99 |
| 7 | 99 |
| 8 | -99 |
| 9 | -99 |
| 10 | -57.3277 |
| 11 | -38.1782 |
| 12 | -0.7343 |
| 13 | -1.0102 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
