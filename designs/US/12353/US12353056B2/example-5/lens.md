# Camera lens, 7 elements, 4.59 mm

- lens: US12353056B2/example-5
- source: US12353056B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements with spherical surfaces only. The focal length is 4.59 mm.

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
| 1 | 1.9413 | 0.6799 | 1.544 / 56 | element 1 |
| 2 | 5.4697 | 0.107 | air |  |
| 3 | 8.7156 | 0.22 | 1.671 / 19.2 | element 2 |
| 4 | 5.063 | 0.1698 | air |  |
| 5 | 10.6084 | 0.3491 | 1.535 / 55.7 | element 3 |
| 6 | -32.4781 | 0.2922 | air |  |
| 7 | -11.766 | 0.22 | 1.671 / 19.2 | element 4 |
| 8 | 315.1824 | 0.2787 | air |  |
| 9 | 4.75 | 0.22 | 1.614 / 25.9 | element 5 |
| 10 | 4.7 | 0.371 | air |  |
| 11 | 6.2257 | 0.4026 | 1.567 / 37.4 | element 6 |
| 12 | -5.1805 | 0.7631 | air |  |
| 13 | 15.9887 | 0.5117 | 1.535 / 55.7 | element 7 |
| 14 | 1.6921 | 0.2 | air |  |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.605 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
