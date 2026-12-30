# Wide-angle lens, 8 elements, 4.48 mm

- lens: US12736776B2/example-6
- source: US12736776B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: not given
- half_field_deg: 47.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 8 elements with spherical surfaces only. The focal length is 4.48 mm, with a half field of
47.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 47.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.013 | 0.622 | 1.497 / 81.6 | element 1 |
| 2 | 6.05 | 0.1 | air |  |
| 3 | 7.973 | 0.22 | 1.68 / 18.2 | element 2 |
| 4 | 4.819 | 0.1 | air |  |
| 5 | 5.289 | 0.319 | 1.535 / 55.7 | element 3 |
| 6 | 23.454 | 0.362 | air |  |
| 7 | -187 | 0.301 | 1.65 / 21.5 | element 4 |
| 8 | -186.188 | 0.207 | air |  |
| 9 | -7.1 | 0.261 | 1.535 / 55.7 | element 5 |
| 10 | -7.169 | 0.156 | air |  |
| 11 | 3.466 | 0.275 | 1.614 / 25.9 | element 6 |
| 12 | 2.532 | 0.173 | air |  |
| 13 | 6.436 | 0.43 | 1.544 / 56 | element 7 |
| 14 | -3.522 | 0.734 | air |  |
| 15 | 22.01 | 0.36 | 1.535 / 55.7 | element 8 |
| 16 | 1.549 | 0.2 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
