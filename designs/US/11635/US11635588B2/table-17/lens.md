# Camera lens, 6 elements, 4.57 mm

- lens: US11635588B2/table-17
- source: US11635588B2
- example: Table 17, in text.md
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
| 1 | infinity | -0.5748 | air | 0 in the patent, stop |
| 2 | 1.5979 | 0.8123 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 5.1427 | 0.1274 | air | 2 in the patent |
| 4 | 21.005 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 6.9885 | 0.2521 | air | 4 in the patent, conic |
| 6 | 21.055 | 0.2954 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | 20.1726 | 0.1584 | air | 6 in the patent, conic |
| 8 | 2229.6734 | 0.325 | 1.65 / 23.5 | 7 in the patent, element 4, conic |
| 9 | 500 | 0.4308 | air | 8 in the patent, conic |
| 10 | 14.5906 | 0.61 | 1.67 / 20.4 | 9 in the patent, element 5, conic |
| 11 | 27.5815 | 0.1212 | air | 10 in the patent, conic |
| 12 | 3.2256 | 0.7981 | 1.64 / 55.7 | 11 in the patent, element 6, conic |
| 13 | 1.8851 | 0.4584 | air | 12 in the patent, conic |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4537 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.0081 |
| 4 | 87.7022 |
| 5 | 4.4979 |
| 6 | 23.1275 |
| 7 | -93.1433 |
| 8 | 99 |
| 9 | 99 |
| 10 | 8.7211 |
| 11 | 24.492 |
| 12 | -0.7535 |
| 13 | -0.9935 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
