# Camera lens, 7 elements, 6.212 mm

- lens: US11988896B2/example-2
- source: US11988896B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.212
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.212 mm.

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
| 1 | 2.29427 | 1.023 | 1.5459 / 56.11 | element 1 |
| 2 | 9.38213 | 0.0628204 | air |  |
| 3 | 6.86138 | 0.26 | 1.6776 / 19.25 | element 2 |
| 4 | 3.86409 | 0.385873 | air |  |
| 5 | 36.4843 | 0.388203 | 1.6187 / 25.95 | element 3 |
| 6 | -754.986 | 0.299696 | air |  |
| 7 | 28.8125 | 0.280109 | 1.6776 / 19.25 | element 4 |
| 8 | 14.8574 | 0.686178 | air |  |
| 9 | 10.1998 | 0.396608 | 1.5704 / 37.36 | element 5 |
| 10 | 7.24956 | 0.420097 | air |  |
| 11 | 2.85191 | 0.672962 | 1.5459 / 56.11 | element 6 |
| 12 | 13.7016 | 0.708767 | air |  |
| 13 | -11.9845 | 0.603752 | 1.5459 / 56.11 | element 7 |
| 14 | 3.3455 | 0.339027 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.462911 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.21249 | mm | 0.0248 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
