# Camera lens, 7 elements, 3.9 mm

- lens: US10921561B2/embodiment-13
- source: US10921561B2
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The focal length is 3.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1619 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3487 | 0.3706 | 1.54 / 55.7 | element 1 |
| 2 | 2.5446 | 0.1788 | air |  |
| 3 | 2.0823 | 0.7299 | 1.55 / 56.1 | element 2 |
| 4 | -5.2706 | 0.0551 | air |  |
| 5 | -492.9556 | 0.22 | 1.67 / 20.4 | element 3 |
| 6 | 2.9832 | 0.3703 | air |  |
| 7 | 69.3195 | 0.3018 | 1.55 / 56.1 | element 4 |
| 8 | 61.4217 | 0.1582 | air |  |
| 9 | 29.1018 | 0.3763 | 1.67 / 20.4 | element 5 |
| 10 | 6.4291 | 0.2053 | air |  |
| 11 | 1.608 | 0.5246 | 1.55 / 56.1 | element 6 |
| 12 | 10.2376 | 0.7876 | air |  |
| 13 | -1.8123 | 0.3 | 1.54 / 55.7 | element 7 |
| 14 | -657.63 | 0.2474 | air |  |
| 15 | infinity | 0.211 | 1.52 / 64.2 |  |
| 16 | infinity | 0.113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
