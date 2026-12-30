# Camera lens, 7 elements, 6.111 mm

- lens: US11988896B2/example-4
- source: US11988896B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.111
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.111 mm.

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
| 1 | 2.31998 | 0.967215 | 1.5459 / 56.11 | element 1 |
| 2 | 9.1314 | 0.0696496 | air |  |
| 3 | 6.81342 | 0.3 | 1.6776 / 19.25 | element 2 |
| 4 | 3.80661 | 0.350527 | air |  |
| 5 | 61.427 | 0.393632 | 1.6187 / 25.95 | element 3 |
| 6 | -42.9241 | 0.298373 | air |  |
| 7 | 45.9659 | 0.3 | 1.6776 / 19.25 | element 4 |
| 8 | 18.8282 | 0.616003 | air |  |
| 9 | 12.2025 | 0.449959 | 1.5704 / 37.36 | element 5 |
| 10 | 6.04715 | 0.324875 | air |  |
| 11 | 2.6353 | 0.777272 | 1.5459 / 56.11 | element 6 |
| 12 | 22.4437 | 0.752502 | air |  |
| 13 | -25.4299 | 0.5 | 1.5361 / 55.66 | element 7 |
| 14 | 2.80931 | 0.339027 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.550965 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.11088 | mm | 0.0244 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
