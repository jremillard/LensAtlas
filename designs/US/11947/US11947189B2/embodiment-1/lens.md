# Camera lens, 9 elements, 5.45 mm

- lens: US11947189B2/embodiment-1
- source: US11947189B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
9 elements with spherical surfaces only. The focal length is 5.45 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.988 | 0.32 | 1.5444 / 55.82 | element 1 |
| 2 | 2.218 | 0.1 | air |  |
| 3 | 1.755 | 0.559 | 1.5444 / 55.82 | element 2 |
| 4 | 6.431 | 0.139 | air |  |
| 5 | 5.144 | 0.462 | 1.64 / 23.54 | element 3 |
| 6 | 2.785 | 0.18 | air |  |
| 7 | 5.688 | 0.608 | 1.5444 / 55.82 | element 4 |
| 8 | -52.817 | 0.313 | air |  |
| 9 | 32.614 | 0.376 | 1.5444 / 55.82 | element 5 |
| 10 | -239.598 | 0.125 | air |  |
| 11 | 4.347 | 0.316 | 1.5444 / 55.82 | element 6 |
| 12 | 4.527 | 0.292 | air |  |
| 13 | -3.311 | 0.22 | 1.64 / 23.54 | element 7 |
| 14 | -3.907 | 0.043 | air |  |
| 15 | 2.725 | 0.935 | 1.5444 / 55.82 | element 8 |
| 16 | 5.396 | 0.769 | air |  |
| 17 | 9.992 | 0.533 | 1.5346 / 55.69 | element 9 |
| 18 | 2.413 | 0.602 | air |  |
| 19 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 20 | infinity | 0.215 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
