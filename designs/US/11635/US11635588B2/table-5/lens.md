# Camera lens, 6 elements, 4.65 mm

- lens: US11635588B2/table-5
- source: US11635588B2
- example: Table 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements with spherical surfaces only. The focal length is 4.65 mm.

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
| 1 | infinity | -0.5842 | air | 0 in the patent, stop |
| 2 | 1.6003 | 0.8244 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 5.1734 | 0.126 | air | 2 in the patent |
| 4 | 21.6322 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 6.0057 | 0.2268 | air | 4 in the patent, conic |
| 6 | 8.8343 | 0.2864 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | 8.5941 | 0.1873 | air | 6 in the patent, conic |
| 8 | 20.2799 | 0.2929 | 1.65 / 23.5 | 7 in the patent, element 4, conic |
| 9 | 500 | 0.5567 | air | 8 in the patent, conic |
| 10 | 21.9294 | 0.6832 | 1.67 / 20.4 | 9 in the patent, element 5, conic |
| 11 | 41.4545 | 0.123 | air | 10 in the patent, conic |
| 12 | 3.4267 | 0.6888 | 1.64 / 55.7 | 11 in the patent, element 6, conic |
| 13 | 1.8221 | 0.4263 | air | 12 in the patent, conic |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.421 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.0027 |
| 4 | 99 |
| 5 | 5.5504 |
| 6 | -1.3607 |
| 7 | -45.9001 |
| 8 | 99 |
| 9 | 99 |
| 10 | 45.752 |
| 11 | 99 |
| 12 | -0.66 |
| 13 | -0.9817 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
