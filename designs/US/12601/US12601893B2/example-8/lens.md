# Camera lens, 8 elements, 4.85 mm

- lens: US12601893B2/example-8
- source: US12601893B2
- example: Example 8, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements with spherical surfaces only. The focal length is 4.85 mm.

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
| 1 | 2.179 | 0.71 | 1.544 / 56 | element 1 |
| 2 | 7.069 | 0.116 | air |  |
| 3 | 9.893 | 0.21 | 1.68 / 18.2 | element 2 |
| 4 | 4.879 | 0.164 | air |  |
| 5 | 7.977 | 0.353 | 1.535 / 55.7 | element 3 |
| 6 | -62.034 | 0.362 | air |  |
| 7 | -15.622 | 0.269 | 1.635 / 24 | element 4 |
| 8 | -27.636 | 0.341 | air |  |
| 9 | 7.932 | 0.271 | 1.567 / 37.4 | element 5 |
| 10 | 5.116 | 0.316 | air |  |
| 11 | 6.57 | 0.465 | 1.544 / 56 | element 6 |
| 12 | -4.683 | 0.385 | air |  |
| 13 | -5.047 | 0.34 | 1.671 / 19.2 | element 7 |
| 14 | -4.761 | 0.429 | air |  |
| 15 | 15.082 | 0.409 | 1.535 / 55.7 | element 8 |
| 16 | 1.678 | 0.25 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
