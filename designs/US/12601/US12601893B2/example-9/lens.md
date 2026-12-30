# Camera lens, 8 elements, 5.45 mm

- lens: US12601893B2/example-9
- source: US12601893B2
- example: Example 9, in text.md
- type: camera lens
- elements: 8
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

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements with spherical surfaces only. The focal length is 5.45 mm.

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
| 1 | 2.153 | 0.784 | 1.544 / 56 | element 1 |
| 2 | 7.384 | 0.16 | air |  |
| 3 | 10.074 | 0.21 | 1.68 / 18.2 | element 2 |
| 4 | 4.629 | 0.149 | air |  |
| 5 | 5.454 | 0.378 | 1.535 / 55.7 | element 3 |
| 6 | 21.207 | 0.451 | air |  |
| 7 | 21.821 | 0.235 | 1.635 / 24 | element 4 |
| 8 | 18.244 | 0.423 | air |  |
| 9 | 7.039 | 0.22 | 1.567 / 37.4 | element 5 |
| 10 | 5.631 | 0.332 | air |  |
| 11 | 8.422 | 0.234 | 1.544 / 56 | element 6 |
| 12 | -8.191 | 0.256 | air |  |
| 13 | -9.296 | 0.404 | 1.671 / 19.2 | element 7 |
| 14 | -8.751 | 0.46 | air |  |
| 15 | 15.974 | 0.36 | 1.535 / 55.7 | element 8 |
| 16 | 1.555 | 0.25 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
