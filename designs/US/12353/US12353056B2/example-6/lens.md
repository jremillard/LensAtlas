# Camera lens, 7 elements, 4.63 mm

- lens: US12353056B2/example-6
- source: US12353056B2
- example: Example 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements with spherical surfaces only. The focal length is 4.63 mm.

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
| 1 | 1.9231 | 0.6946 | 1.544 / 56 | element 1 |
| 2 | 5.6905 | 0.1001 | air |  |
| 3 | 7.9596 | 0.22 | 1.671 / 19.2 | element 2 |
| 4 | 4.4687 | 0.1585 | air |  |
| 5 | 10.7047 | 0.3226 | 1.535 / 55.7 | element 3 |
| 6 | -29.2387 | 0.2937 | air |  |
| 7 | -11.3596 | 0.22 | 1.671 / 19.2 | element 4 |
| 8 | -68.6463 | 0.2904 | air |  |
| 9 | 5.142 | 0.22 | 1.614 / 25.9 | element 5 |
| 10 | 4.7713 | 0.3713 | air |  |
| 11 | 6.1977 | 0.412 | 1.567 / 37.4 | element 6 |
| 12 | -5.7288 | 0.81 | air |  |
| 13 | 18.7357 | 0.5374 | 1.535 / 55.7 | element 7 |
| 14 | 1.6676 | 0.2 | air |  |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5394 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
