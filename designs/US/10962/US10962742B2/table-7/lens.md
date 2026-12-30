# Camera lens, 8 elements, 4.03 mm

- lens: US10962742B2/table-7
- source: US10962742B2
- example: Table 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 4.03 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.82 | 0.2654 | 1.55 / 64.1 | element 1 |
| 2 | 1.8238 | 0.05 | air |  |
| 3 | 1.787 | 0.5525 | 1.55 / 64.1 | element 2 |
| 4 | 19.8177 | 0.063 | air |  |
| 5 | infinity | 0.05 | air | stop in the patent, stop |
| 6 | 4.8398 | 0.2 | 1.67 / 20.4 | 5 in the patent, element 3 |
| 7 | 2.4608 | 0.2598 | air | 6 in the patent |
| 8 | 22.7846 | 0.3789 | 1.55 / 64.1 | 7 in the patent, element 4 |
| 9 | -11.9944 | 0.178 | air | 8 in the patent |
| 10 | -9.6585 | 0.3005 | 1.67 / 20.4 | 9 in the patent, element 5 |
| 11 | -24.1364 | 0.26 | air | 10 in the patent |
| 12 | 16.6803 | 0.3958 | 1.55 / 64.1 | 11 in the patent, element 6 |
| 13 | -79.3095 | 0.0696 | air | 12 in the patent |
| 14 | 245.6637 | 0.4949 | 1.55 / 64.1 | 13 in the patent, element 7 |
| 15 | -1.6863 | 0.3797 | air | 14 in the patent |
| 16 | -2.889 | 0.2305 | 1.54 / 55.7 | 15 in the patent, element 8 |
| 17 | 1.7138 | 0.1961 | air | 16 in the patent |
| 18 | infinity | 0.3 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.4403 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
