# Camera lens, 7 elements, 4.18 mm

- lens: US10921561B2/table-1
- source: US10921561B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The focal length is 4.18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.2691 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8966 | 0.4409 | 1.54 / 55.7 | element 1 |
| 2 | 2.8227 | 0.2279 | air |  |
| 3 | 2.7605 | 0.5365 | 1.55 / 56.1 | element 2 |
| 4 | -9.2694 | 0.0367 | air |  |
| 5 | -497.8584 | 0.22 | 1.67 / 20.4 | element 3 |
| 6 | 3.6857 | 0.4286 | air |  |
| 7 | -107.667 | 0.2512 | 1.67 / 20.4 | element 4 |
| 8 | -148.5791 | 0.1319 | air |  |
| 9 | -40.9435 | 0.4024 | 1.67 / 20.4 | element 5 |
| 10 | 8.8726 | 0.1998 | air |  |
| 11 | 1.5837 | 0.4615 | 1.55 / 56.1 | element 6 |
| 12 | 5.4538 | 0.9597 | air |  |
| 13 | -1.5902 | 0.3 | 1.54 / 55.7 | element 7 |
| 14 | -8.4982 | 0.2289 | air |  |
| 15 | infinity | 0.2081 | 1.52 / 64.2 |  |
| 16 | infinity | 0.113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
