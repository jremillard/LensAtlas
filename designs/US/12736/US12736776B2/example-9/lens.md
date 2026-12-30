# Wide-angle lens, 8 elements, 4.5 mm

- lens: US12736776B2/example-9
- source: US12736776B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: not given
- half_field_deg: 46.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 8 elements with spherical surfaces only. The focal length is 4.5 mm, with a half field of
46.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 46.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.921 | 0.689 | 1.497 / 81.6 | element 1 |
| 2 | 5.995 | 0.1 | air |  |
| 3 | 8.011 | 0.22 | 1.755 / 27.5 | element 2 |
| 4 | 4.327 | 0.116 | air |  |
| 5 | 6.405 | 0.324 | 1.564 / 60.8 | element 3 |
| 6 | 66.198 | 0.34 | air |  |
| 7 | -63.481 | 0.22 | 1.65 / 21.5 | element 4 |
| 8 | -63.5 | 0.34 | air |  |
| 9 | 7.264 | 0.22 | 1.567 / 37.4 | element 5 |
| 10 | 4.216 | 0.24 | air |  |
| 11 | 6.104 | 0.439 | 1.544 / 56 | element 6 |
| 12 | -3.922 | 0.15 | air |  |
| 13 | -5.924 | 0.285 | 1.635 / 24 | element 7 |
| 14 | -6.943 | 0.9 | air |  |
| 15 | 63.531 | 0.226 | 1.535 / 55.7 | element 8 |
| 16 | 1.7 | 0.25 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
