# Camera lens, 7 elements, 4.69 mm

- lens: US12353056B2/example-2
- source: US12353056B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements with spherical surfaces only. The focal length is 4.69 mm.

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
| 1 | 2.0035 | 0.6245 | 1.544 / 56 | element 1 |
| 2 | 7.9396 | 0.1 | air |  |
| 3 | 12.3844 | 0.22 | 1.671 / 19.2 | element 2 |
| 4 | 5.0156 | 0.1897 | air |  |
| 5 | 15.9371 | 0.3317 | 1.535 / 55.7 | element 3 |
| 6 | -12.9628 | 0.3198 | air |  |
| 7 | -16.5044 | 0.22 | 1.671 / 19.2 | element 4 |
| 8 | 127.018 | 0.3096 | air |  |
| 9 | 5.8944 | 0.22 | 1.635 / 24 | element 5 |
| 10 | 3.8803 | 0.328 | air |  |
| 11 | 6.2741 | 0.4233 | 1.567 / 37.4 | element 6 |
| 12 | -3.6294 | 0.8348 | air |  |
| 13 | 46.3653 | 0.4 | 1.544 / 56 | element 7 |
| 14 | 1.805 | 0.1685 | air |  |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
